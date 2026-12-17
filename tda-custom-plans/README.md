# TDA Custom Plans (v3.0)

WordPress plugin for thedriveracademy.ca: plan pricing table, Stripe Checkout,
account creation + welcome email, LearnPress quiz assignment by licence class,
per-user quiz visibility, plan-expiry reminders, a 10-minute WELCOME20 offer popup
and a custom LearnPress profile menu. Shortcodes: `[tda_plans]`, `[tda_my_quizzes]`.

## Install / update
1. Add to `wp-config.php` (keys are no longer stored in the plugin):
   ```php
   define('TDA_STRIPE_SECRET', 'sk_live_or_test_...');
   define('TDA_STRIPE_WEBHOOK_SECRET', 'whsec_...'); // recommended
   // define('TDA_CURRENCY', 'cad');                // default: usd
   // define('TDA_PLANS_PAGE_URL', 'https://thedriveracademy.ca/plans/'); // renew link, auto-detected otherwise
   ```
2. Upload the plugin folder **including `stripe-php-master/`** (not in git).
3. Stripe dashboard → Webhooks → endpoint `https://thedriveracademy.ca/wp-json/tda/v1/stripe-webhook`
   with events `checkout.session.completed` and `checkout.session.async_payment_succeeded`.
4. The DB table upgrade runs automatically on the next page load.

## Where to change things
| What | File |
|---|---|
| Prices, 27% discount, WELCOME20 code / % / minutes, plans, classes per province | `plans-config.php` |
| Welcome popup, leads table `wp_tda_leads`, code email | `welcome-offer.php` |
| Profile menu (My Courses > Learning Material > Quizzes > Orders > Settings > Logout) | `profile-menu.php` |
| Class → quiz IDs (AB + BC) | `quiz-mapping.php` |
| Welcome + reminder emails | `email-template.php` |
| Reminder timing (2 days) | `expiry-reminder.php` (`TDA_REMINDER_DAYS_BEFORE`) |
| Hide instructor / unassigned quizzes, course page redirect | `course-visibility.php` |
| "My Practice Tests" page `[tda_my_quizzes]`, profile expiry date | `my-quizzes.php` |

Customers buy one class per purchase (Class 8 only in British Columbia; Commercial = 1–4).
The class is stored in `license_class`; vehicle is still stored as `car`, `bike`, `truck`.
Purchases made before v3.0 (no class) keep their old bundle (car = 5+7, bike = 6+8, truck = 1–4).

## Welcome offer
Logged-out visitors see a popup once (30-day cookie). After they submit an email, the code
`WELCOME20` is emailed and is valid for **10 minutes from that moment**, once, for that email
only (checked on the server at checkout). Turn it off with `TDA_WELCOME_DISCOUNT` = 0.

## My Practice Tests page
A page **My Practice Tests** (`/my-practice-tests/`) with `[tda_my_quizzes]` is created
automatically. Customers only see the quizzes in their active plan(s) there. The paid
course landing pages (e.g. `/courses/alberta-paid-2/`) redirect customers to it; admins
and instructors can still open them. Quiz pages themselves keep working.

LearnPress course setting: keep **Block content when expired** off for the paid courses
(plan expiry is handled by this plugin). Setting the course Duration to 0 is fine too.
