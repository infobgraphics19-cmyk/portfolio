<?php
/**
 * Plan + pricing configuration.
 *
 * This is the single source of truth for prices. The browser never sends a
 * price: the server looks it up here from the plan key + class.
 */
if (!defined('ABSPATH')) exit;

/* Discounts (percent). */
if (!defined('TDA_BASE_DISCOUNT'))    define('TDA_BASE_DISCOUNT', 27);    // shown on the plan cards
if (!defined('TDA_WELCOME_DISCOUNT')) define('TDA_WELCOME_DISCOUNT', 20); // extra, with the welcome code

/* Welcome offer: code emailed from the popup, valid for N minutes. */
if (!defined('TDA_WELCOME_CODE'))    define('TDA_WELCOME_CODE', 'WELCOME20');
if (!defined('TDA_WELCOME_MINUTES')) define('TDA_WELCOME_MINUTES', 10);

/**
 * Plans shown on the pricing table, in display order.
 * 'days' is stored in wp_tda_payments.plan_days.
 */
function tda_get_plans() {
    return [
        '9' => [
            'days'     => 9,
            'name'     => 'Quick Practice',
            'duration' => '9 Days',
            'badge'    => '',
        ],
        '30' => [
            'days'     => 30,
            'name'     => 'Smart Practice',
            'duration' => '30 Days',
            'badge'    => 'Best Value',
        ],
        '90' => [
            'days'     => 90,
            'name'     => 'Master Practice',
            'duration' => '90 Days',
            'badge'    => '',
        ],
    ];
}

/**
 * Pricing groups. Actual (pre-discount) prices in dollars.
 * 'classes' = licence classes the user can pick, per province.
 */
function tda_get_price_groups() {
    return [
        'car_moto' => [
            'label'   => 'Car & Motorcycle',
            'prices'  => ['9' => 90, '30' => 120, '90' => 270],
            'classes' => [
                'alberta'          => [5, 6, 7],
                'british_columbia' => [5, 6, 7, 8],   // Class 8 only in BC
            ],
        ],
        'commercial' => [
            'label'   => 'Commercial Vehicles',
            'prices'  => ['9' => 120, '30' => 180, '90' => 360],
            'classes' => [
                'alberta'          => [1, 2, 3, 4],
                'british_columbia' => [1, 2, 3, 4],
            ],
        ],
    ];
}

/** Classes a user may buy in a group + province. */
function tda_get_group_classes($group_key, $province) {
    $groups = tda_get_price_groups();
    return $groups[$group_key]['classes'][$province] ?? [];
}

/**
 * Vehicle type stored in the DB for a class (backend keeps car/bike/truck).
 */
function tda_vehicle_for_class($class) {
    $class = (int) $class;
    if (in_array($class, [5, 7], true)) return 'car';
    if (in_array($class, [6, 8], true)) return 'bike';
    if (in_array($class, [1, 2, 3, 4], true)) return 'truck';
    return '';
}

/** Frontend labels. Backend value stays "truck". */
function tda_vehicle_label($vehicle) {
    $labels = [
        'car'   => 'Car',
        'bike'  => 'Motorcycle',
        'truck' => 'Commercial',
    ];
    $vehicle = strtolower((string) $vehicle);
    return $labels[$vehicle] ?? ucfirst($vehicle);
}

function tda_province_label($province) {
    $labels = [
        'alberta'          => 'Alberta',
        'british_columbia' => 'British Columbia',
    ];
    $province = strtolower((string) $province);
    return $labels[$province] ?? ucwords(str_replace('_', ' ', $province));
}

function tda_price_group_for_vehicle($vehicle) {
    return $vehicle === 'truck' ? 'commercial' : (in_array($vehicle, ['car', 'bike'], true) ? 'car_moto' : null);
}

/**
 * Price breakdown in cents for a plan + price group.
 * Returns null for an unknown plan/group.
 *
 * Car 9 days: 9000 -> 27% off = 6570 -> with WELCOME20 = 5256 ($52.56)
 */
function tda_get_plan_pricing($plan_key, $group_key, $with_welcome = false) {
    $plans  = tda_get_plans();
    $groups = tda_get_price_groups();

    if (!isset($plans[$plan_key], $groups[$group_key]['prices'][$plan_key])) {
        return null;
    }

    $actual_cents = (int) round($groups[$group_key]['prices'][$plan_key] * 100);
    $base_pct     = (int) TDA_BASE_DISCOUNT;
    $welcome_pct  = $with_welcome ? (int) TDA_WELCOME_DISCOUNT : 0;

    // Integer maths so we never get 52.559999 style rounding.
    $discounted_cents = (int) round($actual_cents * (100 - $base_pct) / 100);
    $final_cents      = (int) round($actual_cents * (100 - $base_pct) * (100 - $welcome_pct) / 10000);

    return [
        'plan_key'         => $plan_key,
        'days'             => (int) $plans[$plan_key]['days'],
        'actual_cents'     => $actual_cents,
        'discounted_cents' => $discounted_cents,
        'final_cents'      => $final_cents,
        'base_pct'         => $base_pct,
        'welcome_pct'      => $welcome_pct,
    ];
}

function tda_format_money($cents) {
    $cents = (int) $cents;
    return '$' . ($cents % 100 === 0 ? number_format($cents / 100) : number_format($cents / 100, 2));
}

/** Human plan label from stored plan_days (old trial rows included). */
function tda_plan_label_from_days($days) {
    foreach (tda_get_plans() as $plan) {
        if ((int) $plan['days'] === (int) $days) {
            return $plan['name'] . ' (' . $plan['duration'] . ')';
        }
    }
    return (int) $days === 1 ? 'Trial (24 Hours)' : (int) $days . ' Days';
}
