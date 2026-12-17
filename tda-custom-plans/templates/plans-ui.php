<?php
if (!defined('ABSPATH')) exit;

$tda_plans    = tda_get_plans();
$tda_groups   = tda_get_price_groups();
$tda_user     = wp_get_current_user();
$tda_email    = $tda_user && $tda_user->exists() ? $tda_user->user_email : '';
$tda_first    = array_key_first($tda_groups);
$tda_features = [
    '180+ Exam-Style Practice Questions',
    'Real Knowledge Test Simulations',
    'Timed Practice Tests',
    'Exclusive Student Dashboard',
    'Ad-Free Learning Experience',
    'Access Anytime, Anywhere',
    'Unlimited Practice Attempts',
    'Detailed Performance Tracking',
];
$tda_class_hints = [
    1 => 'Semi-trailer trucks',
    2 => 'Buses',
    3 => 'Heavy trucks',
    4 => 'Taxis, ambulances & small buses',
    5 => 'Cars & light trucks',
    6 => 'Motorcycles',
    7 => 'Learner’s licence',
    8 => 'Motorcycle learner’s licence',
];
?>
<div id="tda-plans">

    <!-- Welcome offer countdown (shown by JS after the popup email is submitted) -->
    <div id="tda-offer-banner" class="tda-offer-hidden" role="status">
        ⏰ Your extra <?php echo (int) TDA_WELCOME_DISCOUNT; ?>% discount code (check your email) expires in
        <strong id="tda-offer-countdown">10:00</strong>
    </div>

    <!-- VEHICLE GROUP TABS -->
    <div class="tda-group-tabs" role="tablist">
        <?php foreach ($tda_groups as $group_key => $group) : ?>
            <button type="button" role="tab"
                class="tda-group-tab<?php echo $group_key === $tda_first ? ' is-active' : ''; ?>"
                data-group="<?php echo esc_attr($group_key); ?>"
                aria-selected="<?php echo $group_key === $tda_first ? 'true' : 'false'; ?>">
                <?php echo esc_html($group['label']); ?>
            </button>
        <?php endforeach; ?>
    </div>

    <?php foreach ($tda_groups as $group_key => $group) : ?>
    <!-- PRICING TABLE: <?php echo esc_html($group['label']); ?> -->
    <div class="tda-pricing-table<?php echo $group_key === $tda_first ? '' : ' tda-hidden'; ?>"
         data-group="<?php echo esc_attr($group_key); ?>">

        <?php foreach ($tda_plans as $plan_key => $plan) :
            $pricing = tda_get_plan_pricing($plan_key, $group_key);
            $welcome = tda_get_plan_pricing($plan_key, $group_key, true);
            if (!$pricing) continue;
            $is_featured = !empty($plan['badge']);
        ?>
        <div class="tda-plan<?php echo $is_featured ? ' tda-popular' : ''; ?>">
            <?php if ($is_featured) : ?>
                <span class="tda-badge"><?php echo esc_html($plan['badge']); ?></span>
            <?php endif; ?>

            <h3><?php echo esc_html($plan['name']); ?></h3>
            <p class="tda-duration"><?php echo esc_html($plan['duration']); ?></p>

            <p class="tda-actual-price"><del><?php echo esc_html(tda_format_money($pricing['actual_cents'])); ?></del>
                <span class="tda-save"><?php echo (int) $pricing['base_pct']; ?>% OFF</span></p>

            <p class="tda-price"><?php echo esc_html(tda_format_money($pricing['final_cents'])); ?></p>

            <p class="tda-discount-note">
                Only <strong><?php echo esc_html(tda_format_money($welcome['final_cents'])); ?></strong>
                with your <?php echo (int) TDA_WELCOME_DISCOUNT; ?>% welcome code
            </p>

            <ul class="tda-features">
                <?php foreach ($tda_features as $feature) : ?>
                    <li><i aria-hidden="true" class="icon icon-tick cst-icn"></i><?php echo esc_html($feature); ?></li>
                <?php endforeach; ?>
            </ul>

            <button type="button" class="tda-btn tda-select-plan"
                data-plan="<?php echo esc_attr($plan_key); ?>"
                data-group="<?php echo esc_attr($group_key); ?>"
                data-name="<?php echo esc_attr($plan['name'] . ' – ' . $plan['duration']); ?>"
                data-price="<?php echo (int) $pricing['final_cents']; ?>"
                data-price-welcome="<?php echo (int) $welcome['final_cents']; ?>">
                Select <?php echo esc_html($plan['duration']); ?> Plan
            </button>
        </div>
        <?php endforeach; ?>

    </div>
    <?php endforeach; ?>

<!-- Checkout popup -->
<div id="tda-popup-overlay"></div>

<div id="tda-popup" role="dialog" aria-modal="true" aria-labelledby="tda-selected-plan-text">
    <button type="button" id="tda-close-popup" aria-label="Close">×</button>

    <h3 id="tda-selected-plan-text"></h3>

    <!-- 1. Province -->
    <div class="tda-step">
        <h4>1. Select Province</h4>
        <select id="tda-province-popup">
            <option value="">Select Province</option>
            <?php foreach (tda_get_provinces() as $province) : ?>
                <option value="<?php echo esc_attr($province); ?>"><?php echo esc_html(tda_province_label($province)); ?></option>
            <?php endforeach; ?>
        </select>
    </div>

    <!-- 2. Class (filtered by JS for the selected tab + province) -->
    <div class="tda-step">
        <h4>2. Select Class</h4>
        <p class="tda-hint" id="tda-class-hint">Select a province first.</p>
        <div class="tda-class-list">
            <?php foreach ($tda_groups as $group_key => $group) :
                $all_classes = array_unique(array_merge(...array_values($group['classes'])));
                sort($all_classes);
                foreach ($all_classes as $class) :
                    $provinces = [];
                    foreach ($group['classes'] as $prov => $classes) {
                        if (in_array($class, $classes, true)) $provinces[] = $prov;
                    }
            ?>
                <label class="tda-class-option tda-hidden"
                    data-group="<?php echo esc_attr($group_key); ?>"
                    data-provinces="<?php echo esc_attr(implode(' ', $provinces)); ?>">
                    <input type="radio" name="tda_class" value="<?php echo (int) $class; ?>">
                    <span><strong>Class <?php echo (int) $class; ?></strong>
                        <small><?php echo esc_html($tda_class_hints[$class] ?? ''); ?></small></span>
                </label>
            <?php endforeach; endforeach; ?>
        </div>
    </div>

    <!-- 3. Email -->
    <div class="tda-step">
        <h4>3. Email</h4>
        <input type="email" id="tda-email" placeholder="Enter your email"
            value="<?php echo esc_attr($tda_email); ?>" <?php echo $tda_email ? 'readonly' : ''; ?>>
    </div>

    <!-- 4. Discount code -->
    <div class="tda-step">
        <h4>4. Discount Code <small>(optional)</small></h4>
        <div class="tda-code-row">
            <input type="text" id="tda-code" placeholder="e.g. <?php echo esc_attr(TDA_WELCOME_CODE); ?>" autocomplete="off">
            <button type="button" id="tda-apply-code" class="tda-btn tda-btn--outline">Apply</button>
        </div>
        <p id="tda-code-msg" class="tda-hint" role="status"></p>
    </div>

    <div class="tda-total">
        Total: <del id="tda-total-old" class="tda-hidden"></del> <strong id="tda-total"></strong>
    </div>

    <input type="hidden" id="tda-selected-plan" name="plan">
    <input type="hidden" id="tda-selected-group" name="group">

    <p id="tda-error" class="tda-error" role="alert"></p>

    <button type="button" id="tda-continue" class="tda-btn">Continue to Payment</button>
</div>

</div>
