<?php
/**
 * Welcome offer:
 *  1. First-time visitor sees a popup: "Enroll with us within 10 minutes to get 20% more off".
 *  2. They submit their email -> we email them the code (WELCOME20) and
 *     start a 10-minute window for that email (stored server-side).
 *  3. They are redirected to the plans page; the code only works for that
 *     email, inside the window, once.
 */
if (!defined('ABSPATH')) exit;

function tda_leads_table() {
    global $wpdb;
    return $wpdb->prefix . 'tda_leads';
}

/** Settings passed to plans.js. */
function tda_get_offer_js_config() {
    return [
        'enabled' => !is_user_logged_in() && !tda_is_offer_excluded_page(),
        'minutes' => (int) TDA_WELCOME_MINUTES,
        'percent' => (int) TDA_WELCOME_DISCOUNT,
    ];
}

/** Don't interrupt payment / dashboard pages. */
function tda_is_offer_excluded_page() {
    $path = trim((string) wp_parse_url($_SERVER['REQUEST_URI'] ?? '', PHP_URL_PATH), '/');
    foreach (['payment-success', 'payment-cancel', 'lp-profile', 'wp-login.php', 'my-practice-tests'] as $skip) {
        if ($path === $skip || strpos($path, $skip . '/') === 0) return true;
    }
    return is_admin();
}

/* ------------------------------------------------------------------
 * Popup markup (shown by plans.js on the first visit)
 * ------------------------------------------------------------------ */
add_action('wp_footer', function () {
    if (is_user_logged_in() || tda_is_offer_excluded_page()) return;
    $minutes = (int) TDA_WELCOME_MINUTES;
    $percent = (int) TDA_WELCOME_DISCOUNT;
    ?>
<div id="tda-offer-overlay" class="tda-offer-hidden"></div>
<div id="tda-offer" class="tda-offer-hidden" role="dialog" aria-modal="true" aria-labelledby="tda-offer-title">
    <button type="button" id="tda-offer-close" aria-label="Close">×</button>

    <div id="tda-offer-form-step">
        <p class="tda-offer-kicker">Limited time offer</p>
        <h3 id="tda-offer-title">Enroll with us within <?php echo $minutes; ?> minutes to get <?php echo $percent; ?>% more off</h3>
        <p class="tda-offer-text">Enter your email and we’ll send you your discount code.</p>
        <form id="tda-offer-form" novalidate>
            <input type="email" id="tda-offer-email" placeholder="Enter your email" required autocomplete="email">
            <button type="submit" id="tda-offer-submit" class="tda-btn">Get My Code</button>
            <p id="tda-offer-error" class="tda-error" role="alert"></p>
        </form>
    </div>

    <div id="tda-offer-done-step" class="tda-offer-hidden">
        <h3>Check your inbox!</h3>
        <p class="tda-offer-text">We have sent you a discount code in your email. Use it within <strong><?php echo $minutes; ?> minutes</strong> at checkout.</p>
        <p class="tda-offer-text">Taking you to our plans…</p>
    </div>
</div>
    <?php
}, 50);

/* ------------------------------------------------------------------
 * AJAX: claim the offer (email -> send code)
 * ------------------------------------------------------------------ */
add_action('wp_ajax_tda_claim_offer', 'tda_claim_offer');
add_action('wp_ajax_nopriv_tda_claim_offer', 'tda_claim_offer');

function tda_claim_offer() {
    check_ajax_referer('tda_plans_nonce', 'nonce');
    global $wpdb;

    $email = sanitize_email(wp_unslash($_POST['email'] ?? ''));
    if (!is_email($email)) {
        wp_send_json_error('Please enter a valid email address.');
    }

    // Basic abuse limit: 5 claims per IP per hour.
    $ip_key = 'tda_offer_ip_' . md5($_SERVER['REMOTE_ADDR'] ?? '');
    $hits   = (int) get_transient($ip_key);
    if ($hits >= 5) {
        wp_send_json_error('Too many attempts. Please try again later.');
    }
    set_transient($ip_key, $hits + 1, HOUR_IN_SECONDS);

    $table = tda_leads_table();
    $lead  = $wpdb->get_row($wpdb->prepare("SELECT * FROM {$table} WHERE email = %s", $email));

    if ($lead) {
        // The 10 minutes start once per email; re-submitting does not restart them.
        if (!empty($lead->used_payment_id) || strtotime($lead->expires_at . ' UTC') <= time()) {
            wp_send_json_success([
                'sent'      => false,
                'message'   => 'The welcome offer for this email has already been used or has expired.',
                'plans_url' => tda_get_plans_page_url(),
            ]);
        }
    } else {
        $now = time();
        $row = [
            'email'      => $email,
            'created_at' => gmdate('Y-m-d H:i:s', $now),
            'expires_at' => gmdate('Y-m-d H:i:s', $now + TDA_WELCOME_MINUTES * MINUTE_IN_SECONDS),
        ];
        if (!$wpdb->insert($table, $row)) {
            // Table missing (e.g. deleted manually): rebuild once.
            tda_create_payment_table();
            $wpdb->insert($table, $row);
        }
        $lead = $wpdb->get_row($wpdb->prepare("SELECT * FROM {$table} WHERE email = %s", $email));
    }

    if (!$lead) {
        wp_send_json_error('Something went wrong. Please try again.');
    }

    tda_send_welcome_code_email($email, $lead->expires_at);

    wp_send_json_success([
        'sent'      => true,
        'email'     => $email,
        'deadline'  => strtotime($lead->expires_at . ' UTC'),   // unix seconds
        'plans_url' => tda_get_plans_page_url(),
    ]);
}

/* ------------------------------------------------------------------
 * Code validation
 * ------------------------------------------------------------------ */

/**
 * @return array{valid: bool, message: string, deadline: int}
 */
function tda_check_welcome_code($code, $email) {
    global $wpdb;

    if (strtoupper(trim((string) $code)) !== strtoupper(TDA_WELCOME_CODE)) {
        return ['valid' => false, 'message' => 'This discount code is not valid.', 'deadline' => 0];
    }

    $lead = $wpdb->get_row(
        $wpdb->prepare("SELECT * FROM " . tda_leads_table() . " WHERE email = %s", sanitize_email($email))
    );

    if (!$lead) {
        return ['valid' => false, 'message' => 'Use the same email the code was sent to.', 'deadline' => 0];
    }
    if (!empty($lead->used_payment_id)) {
        return ['valid' => false, 'message' => 'This discount code has already been used.', 'deadline' => 0];
    }

    $deadline = strtotime($lead->expires_at . ' UTC');
    if ($deadline <= time()) {
        return ['valid' => false, 'message' => 'Sorry, your ' . TDA_WELCOME_MINUTES . '-minute discount has expired. Remove the code to continue.', 'deadline' => $deadline];
    }

    return ['valid' => true, 'message' => TDA_WELCOME_DISCOUNT . '% extra discount applied!', 'deadline' => $deadline];
}

function tda_mark_welcome_code_used($email, $payment_id) {
    global $wpdb;
    $wpdb->query(
        $wpdb->prepare(
            "UPDATE " . tda_leads_table() . " SET used_payment_id = %d WHERE email = %s AND used_payment_id IS NULL",
            $payment_id,
            $email
        )
    );
}

// Live check from the checkout popup (price preview only; checkout re-checks).
add_action('wp_ajax_tda_check_code', 'tda_ajax_check_code');
add_action('wp_ajax_nopriv_tda_check_code', 'tda_ajax_check_code');

function tda_ajax_check_code() {
    check_ajax_referer('tda_plans_nonce', 'nonce');

    $email = sanitize_email(wp_unslash($_POST['email'] ?? ''));
    if (is_user_logged_in()) {
        $email = wp_get_current_user()->user_email;
    }
    $result = tda_check_welcome_code(sanitize_text_field(wp_unslash($_POST['code'] ?? '')), $email);

    wp_send_json_success($result);
}

/* ------------------------------------------------------------------
 * Email with the code
 * ------------------------------------------------------------------ */
function tda_send_welcome_code_email($email, $expires_at_gmt) {
    $code    = TDA_WELCOME_CODE;
    $percent = (int) TDA_WELCOME_DISCOUNT;
    $minutes = (int) TDA_WELCOME_MINUTES;
    $until   = tda_format_gmt_date($expires_at_gmt, 'g:i A');

    $subject = "Your {$percent}% discount code: {$code}";

    $message = "
    <p>Hi Dear,</p>

    <p>Thanks for visiting <strong>The Driver’s Academy</strong>! Here is your extra <strong>{$percent}% off</strong> discount code:</p>

    <p style='font-size:26px;font-weight:bold;letter-spacing:3px;padding:12px 20px;border:2px dashed #e53935;display:inline-block;'>" . esc_html($code) . "</p>

    <p>Enter it at checkout within <strong>{$minutes} minutes</strong> (before " . esc_html($until) . ") using this email address.</p>
    " . tda_email_button(tda_get_plans_page_url(), 'Choose My Plan') . "

    <p>Wishing you the best on your driving journey!</p>

    <br>

    <p>Thanks,<br>
    The Driver’s Academy Team</p>
    ";

    $sent = wp_mail($email, $subject, $message, ['Content-Type: text/html; charset=UTF-8']);
    error_log('TDA OFFER EMAIL ' . ($sent ? 'SENT' : 'FAILED') . ' TO: ' . $email);
    return $sent;
}
