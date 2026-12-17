<?php
/**
 * LearnPress profile (dashboard) menu for students:
 *   My Courses > Learning Material > Quizzes > Orders > Settings > Logout
 *
 * - Learning Material = the "My Practice Tests" list ([tda_my_quizzes])
 * - Orders            = Stripe payments from wp_tda_payments
 * Admin / instructor profiles keep the default LearnPress menu.
 */
if (!defined('ABSPATH')) exit;

add_filter('learn-press/get-profile-tabs', 'tda_profile_tabs', 20, 3);

function tda_profile_tabs($tabs, $user_of_profile = null, $user_current = null) {
    if (!is_array($tabs)) return $tabs;

    $profile_user_id = ($user_of_profile && method_exists($user_of_profile, 'get_id')) ? (int) $user_of_profile->get_id() : get_current_user_id();
    if (tda_user_bypasses_restrictions($profile_user_id)) {
        return $tabs;
    }

    $menu = [];

    // LearnPress 4.4 calls the student tab "my-courses"; older versions "courses".
    $courses_key = isset($tabs['my-courses']) ? 'my-courses' : (isset($tabs['courses']) ? 'courses' : null);
    if ($courses_key) {
        $menu[$courses_key] = array_merge($tabs[$courses_key], ['title' => 'My Courses', 'priority' => 10]);
    }

    $menu['learning-material'] = [
        'title'    => 'Learning Material',
        'slug'     => 'learning-material',
        'callback' => 'tda_profile_tab_learning_material',
        'priority' => 20,
        'icon'     => '<i class="lp-icon-book-open"></i>',
    ];

    if (isset($tabs['quizzes'])) {
        $menu['quizzes'] = array_merge($tabs['quizzes'], ['title' => 'Quizzes', 'priority' => 30]);
    }

    $menu['orders'] = array_merge($tabs['orders'] ?? ['slug' => 'orders', 'icon' => '<i class="lp-icon-shopping-cart"></i>'], [
        'title'    => 'Orders',
        'callback' => 'tda_profile_tab_orders',
        'priority' => 40,
    ]);
    unset($menu['orders']['sections']);

    if (isset($tabs['settings'])) {
        $menu['settings'] = array_merge($tabs['settings'], ['title' => 'Settings', 'priority' => 50]);
    }
    if (isset($tabs['logout'])) {
        $menu['logout'] = array_merge($tabs['logout'], ['title' => 'Logout', 'priority' => 60]);
    }

    return $menu;
}

/** Only the profile owner sees their tests / orders. */
function tda_profile_is_own($user) {
    $profile_id = ($user && method_exists($user, 'get_id')) ? (int) $user->get_id() : get_current_user_id();
    return $profile_id && $profile_id === get_current_user_id();
}

function tda_profile_tab_learning_material($tab_key = '', $tab = null, $user = null) {
    return tda_profile_is_own($user) ? tda_render_my_quizzes() : '';
}

function tda_profile_tab_orders($tab_key = '', $tab = null, $user = null) {
    global $wpdb;
    if (!tda_profile_is_own($user)) return '';
    $user_id = get_current_user_id();

    $rows = $wpdb->get_results(
        $wpdb->prepare(
            "SELECT * FROM {$wpdb->prefix}tda_payments
             WHERE user_id = %d AND payment_status = 'paid'
             ORDER BY id DESC",
            $user_id
        )
    );

    if (!$rows) {
        return '<div class="tda-myq"><p class="tda-myq-notice">You have no orders yet. <a href="' . esc_url(tda_get_plans_page_url()) . '">Choose a plan</a>.</p></div>';
    }

    $now = time();
    ob_start();
    ?>
    <div class="tda-orders lp-table-wrap">
        <table class="lp-list-table tda-orders-table">
            <thead>
                <tr>
                    <th>Order</th>
                    <th>Date</th>
                    <th>Plan</th>
                    <th>Province</th>
                    <th>Class</th>
                    <th>Amount</th>
                    <th>Valid Until</th>
                    <th>Status</th>
                </tr>
            </thead>
            <tbody>
            <?php foreach ($rows as $row) :
                $active = $row->expires_at && strtotime($row->expires_at . ' UTC') > $now;
            ?>
                <tr>
                    <td>#<?php echo (int) $row->id; ?></td>
                    <td><?php echo esc_html(tda_format_gmt_date($row->paid_at ?: get_gmt_from_date($row->created_at))); ?></td>
                    <td><?php echo esc_html(tda_plan_label_from_days($row->plan_days)); ?></td>
                    <td><?php echo esc_html(tda_province_label($row->province)); ?></td>
                    <td><?php echo esc_html(tda_grant_classes_label($row)); ?></td>
                    <td>
                        <?php echo esc_html(tda_format_money((int) round($row->plan_price * 100))); ?>
                        <?php if (!empty($row->discount_code)) : ?>
                            <small>(<?php echo esc_html($row->discount_code); ?>)</small>
                        <?php endif; ?>
                    </td>
                    <td><?php echo esc_html(tda_format_gmt_date($row->expires_at)); ?></td>
                    <td><span class="tda-myq-status tda-myq-status--<?php echo $active ? 'passed' : 'failed'; ?>"><?php echo $active ? 'Active' : 'Expired'; ?></span></td>
                </tr>
            <?php endforeach; ?>
            </tbody>
        </table>
    </div>
    <?php
    return ob_get_clean();
}
