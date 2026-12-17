jQuery(function ($) {

    var cfg = window.TDA || {};

    /* ------------------------------------------------------------
     * Small storage helpers (private mode safe)
     * ------------------------------------------------------------ */
    function store(key, value) {
        try { localStorage.setItem(key, JSON.stringify(value)); } catch (e) {}
    }
    function load(key) {
        try { return JSON.parse(localStorage.getItem(key) || 'null'); } catch (e) { return null; }
    }
    function setCookie(name, value, days) {
        document.cookie = name + '=' + value + ';path=/;max-age=' + (days * 86400) + ';SameSite=Lax';
    }
    function hasCookie(name) {
        return document.cookie.split(';').some(function (c) { return $.trim(c).indexOf(name + '=') === 0; });
    }
    function money(cents) {
        cents = parseInt(cents, 10) || 0;
        return '$' + (cents % 100 === 0 ? (cents / 100).toString() : (cents / 100).toFixed(2));
    }

    /* ------------------------------------------------------------
     * 1. Welcome offer popup (first visit, logged-out visitors)
     * ------------------------------------------------------------ */
    var $offer        = $('#tda-offer');
    var $offerOverlay = $('#tda-offer-overlay');

    function closeOffer() {
        $offer.addClass('tda-offer-hidden');
        $offerOverlay.addClass('tda-offer-hidden');
        setCookie('tda_offer_seen', '1', 30);
    }

    if ($offer.length && cfg.offer && cfg.offer.enabled && !hasCookie('tda_offer_seen')) {
        setTimeout(function () {
            $offer.removeClass('tda-offer-hidden');
            $offerOverlay.removeClass('tda-offer-hidden');
            $('#tda-offer-email').trigger('focus');
        }, 1500);
    }

    $('#tda-offer-close').on('click', closeOffer);
    $offerOverlay.on('click', closeOffer);

    function goToPlans() {
        var onPlans = $('#tda-plans').length > 0;
        if (onPlans || !cfg.plans_url) {
            closeOffer();
            startBanner();
            return;
        }
        window.location.href = cfg.plans_url;
    }

    $('#tda-offer-form').on('submit', function (e) {
        e.preventDefault();
        var $btn  = $('#tda-offer-submit');
        var email = $.trim($('#tda-offer-email').val());
        var $err  = $('#tda-offer-error').text('');

        if (!email) {
            $err.text('Please enter your email.');
            return;
        }

        $btn.prop('disabled', true).text('Sending…');

        $.post(cfg.ajax_url, { action: 'tda_claim_offer', nonce: cfg.nonce, email: email })
            .done(function (res) {
                if (!res.success) {
                    $err.text(res.data || 'Something went wrong. Please try again.');
                    $btn.prop('disabled', false).text('Get My Code');
                    return;
                }
                setCookie('tda_offer_seen', '1', 30);

                if (res.data.sent) {
                    store('tda_offer', { email: res.data.email, deadline: res.data.deadline });
                    $('#tda-offer-form-step').addClass('tda-offer-hidden');
                    $('#tda-offer-done-step').removeClass('tda-offer-hidden');
                    setTimeout(goToPlans, 3000);
                } else {
                    $err.text(res.data.message);
                    setTimeout(goToPlans, 3000);
                }
            })
            .fail(function () {
                $err.text('Something went wrong. Please try again.');
                $btn.prop('disabled', false).text('Get My Code');
            });
    });

    /* ------------------------------------------------------------
     * 2. Countdown banner on the plans page
     * ------------------------------------------------------------ */
    var bannerTimer = null;
    function startBanner() {
        var offer   = load('tda_offer');
        var $banner = $('#tda-offer-banner');
        if (!$banner.length || !offer || !offer.deadline) return;

        clearInterval(bannerTimer);
        function tick() {
            var left = Math.floor(offer.deadline - Date.now() / 1000);
            if (left <= 0) {
                clearInterval(bannerTimer);
                $banner.addClass('tda-offer-hidden');
                return;
            }
            var m = Math.floor(left / 60), s = left % 60;
            $('#tda-offer-countdown').text(m + ':' + (s < 10 ? '0' : '') + s);
            $banner.removeClass('tda-offer-hidden');
        }
        tick();
        bannerTimer = setInterval(tick, 1000);
    }
    startBanner();

    /* ------------------------------------------------------------
     * 3. Plans page + checkout popup
     * ------------------------------------------------------------ */
    var $popup   = $('#tda-popup');
    var $overlay = $('#tda-popup-overlay');
    var $error   = $('#tda-error');

    if (!$popup.length) {
        return;
    }

    var current = { plan: '', group: '', price: 0, priceWelcome: 0, codeValid: false };

    // Tabs: Car & Motorcycle / Commercial
    $('.tda-group-tab').on('click', function () {
        var group = $(this).data('group');
        $('.tda-group-tab').removeClass('is-active').attr('aria-selected', 'false');
        $(this).addClass('is-active').attr('aria-selected', 'true');
        $('.tda-pricing-table').addClass('tda-hidden')
            .filter('[data-group="' + group + '"]').removeClass('tda-hidden');
    });

    function updateTotal() {
        if (current.codeValid) {
            $('#tda-total-old').text(money(current.price)).removeClass('tda-hidden');
            $('#tda-total').text(money(current.priceWelcome));
        } else {
            $('#tda-total-old').addClass('tda-hidden');
            $('#tda-total').text(money(current.price));
        }
    }

    function filterClasses() {
        var province = $('#tda-province-popup').val();
        var $options = $('.tda-class-option');

        $options.addClass('tda-hidden');
        if (!province) {
            $('#tda-class-hint').text('Select a province first.').show();
            $options.find('input').prop('checked', false);
            return;
        }
        $('#tda-class-hint').hide();

        $options.each(function () {
            var $o  = $(this);
            var ok  = $o.data('group') === current.group &&
                      (' ' + $o.data('provinces') + ' ').indexOf(' ' + province + ' ') !== -1;
            $o.toggleClass('tda-hidden', !ok);
            if (!ok) $o.find('input').prop('checked', false);
        });
    }

    // Plan selected -> open popup
    $('.tda-select-plan').on('click', function (e) {
        e.preventDefault();
        var $b = $(this);

        current.plan         = String($b.data('plan'));
        current.group        = $b.data('group');
        current.price        = parseInt($b.data('price'), 10);
        current.priceWelcome = parseInt($b.data('price-welcome'), 10);

        $('#tda-selected-plan').val(current.plan);
        $('#tda-selected-group').val(current.group);
        $('#tda-selected-plan-text').text($b.data('name'));

        // Pre-fill the email used for the welcome offer.
        var offer  = load('tda_offer');
        var $email = $('#tda-email');
        if (offer && offer.email && !$email.prop('readonly') && !$email.val()) {
            $email.val(offer.email);
        }

        filterClasses();
        updateTotal();
        $error.text('');
        $popup.show();
        $overlay.show();
    });

    $('#tda-province-popup').on('change', filterClasses);

    function closePopup() {
        $popup.hide();
        $overlay.hide();
    }
    $('#tda-close-popup').on('click', closePopup);
    $overlay.on('click', closePopup);

    // Discount code
    function resetCode() {
        current.codeValid = false;
        $('#tda-code-msg').text('').removeClass('is-ok is-bad');
        updateTotal();
    }
    $('#tda-code, #tda-email').on('input', resetCode);

    $('#tda-apply-code').on('click', function () {
        var code  = $.trim($('#tda-code').val());
        var email = $.trim($('#tda-email').val());
        var $msg  = $('#tda-code-msg').removeClass('is-ok is-bad');

        if (!code) { $msg.text('Enter your discount code.').addClass('is-bad'); return; }
        if (!email) { $msg.text('Enter your email first.').addClass('is-bad'); return; }

        $msg.text('Checking…');
        $.post(cfg.ajax_url, { action: 'tda_check_code', nonce: cfg.nonce, code: code, email: email })
            .done(function (res) {
                var r = res && res.data ? res.data : {};
                current.codeValid = !!r.valid;
                $msg.text(r.message || 'Could not check the code.').addClass(r.valid ? 'is-ok' : 'is-bad');
                updateTotal();
            })
            .fail(function () {
                $msg.text('Could not check the code. Please try again.').addClass('is-bad');
            });
    });

    // Continue -> create payment + Stripe Checkout, then redirect
    $('#tda-continue').on('click', function (e) {
        e.preventDefault();

        var $btn     = $(this);
        var province = $('#tda-province-popup').val();
        var cls      = $popup.find('input[name="tda_class"]:checked').val();
        var email    = $.trim($('#tda-email').val());
        var code     = $.trim($('#tda-code').val());

        if (!current.plan || !province || !cls || !email) {
            $error.text('Please select a province, a class and enter your email.');
            return;
        }

        $btn.prop('disabled', true).text('Redirecting to payment…');
        $error.text('');

        $.post(cfg.ajax_url, {
            action: 'tda_start_checkout',
            nonce: cfg.nonce,
            plan: current.plan,
            group: current.group,
            province: province,
            'class': cls,
            email: email,
            code: code
        }).done(function (res) {
            if (res.success && res.data.url) {
                window.location.href = res.data.url;
                return;
            }
            $error.text(res.data || 'Could not start payment. Please try again.');
            $btn.prop('disabled', false).text('Continue to Payment');
        }).fail(function () {
            $error.text('Could not start payment. Please try again.');
            $btn.prop('disabled', false).text('Continue to Payment');
        });
    });
});

// After payment: redirect to My Practice Tests
window.addEventListener('load', function () {

    if (window.location.pathname.replace(/\/$/, '') !== '/payment-success') {
        return;
    }

    var seconds = 5;
    var countdown = document.getElementById('countdown');

    var timer = setInterval(function () {
        seconds--;
        if (countdown) {
            countdown.textContent = seconds;
        }
        if (seconds <= 0) {
            clearInterval(timer);
            window.location.href = (window.TDA && TDA.my_tests_url) || '/lp-profile/';
        }
    }, 1000);
});
