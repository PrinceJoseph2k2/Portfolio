/* =============================================================
   Prince Joseph Gaga-a — Portfolio
   main.js
   Path: myportfolio/static/myportfolio/js/main.js
   ============================================================= */


/* ─────────────────────────────────────────
   1. SCROLL REVEAL
   Adds .in to .reveal, .stagger, .line-anim
   elements when they enter the viewport.
───────────────────────────────────────── */
(function initScrollReveal() {
    const observer = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
            if (entry.isIntersecting) {
                entry.target.classList.add('in');
            }
        });
    }, { threshold: 0.12 });

    document.querySelectorAll('.reveal, .stagger, .line-anim').forEach(function (el) {
        observer.observe(el);
    });
}());


/* ─────────────────────────────────────────
   2. ACTIVE NAV LINK
   Marks the current page's nav link active.
───────────────────────────────────────── */
(function initActiveNav() {
    var path = window.location.pathname;
    document.querySelectorAll('.nav-link').forEach(function (a) {
        if (a.getAttribute('href') === path) {
            a.classList.add('active');
        }
    });
}());


/* ─────────────────────────────────────────
   3. SKILL BAR ANIMATION  (skills page)
   Triggers the CSS width transition on each
   .skill-row when it scrolls into view.
───────────────────────────────────────── */
(function initSkillBars() {
    var rows = document.querySelectorAll('.skill-row');
    if (!rows.length) return;

    var barObserver = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
            if (entry.isIntersecting) {
                setTimeout(function () {
                    entry.target.classList.add('animated');
                }, 100);
                barObserver.unobserve(entry.target);
            }
        });
    }, { threshold: 0.2 });

    rows.forEach(function (row) {
        barObserver.observe(row);
    });
}());


/* ─────────────────────────────────────────
   4. NAVBAR SCROLL SHADOW  (all pages)
   Adds a subtle shadow to the navbar when
   the user scrolls past 10 px.
───────────────────────────────────────── */
(function initNavbarScroll() {
    var navbar = document.querySelector('.navbar');
    if (!navbar) return;

    window.addEventListener('scroll', function () {
        if (window.scrollY > 10) {
            navbar.style.boxShadow = '0 2px 20px rgba(10,10,10,.06)';
        } else {
            navbar.style.boxShadow = 'none';
        }
    }, { passive: true });
}());


/* ─────────────────────────────────────────
   5. CONTACT FORM — basic client validation
   Shows a native-style inline error if a
   required field is empty on submit.
───────────────────────────────────────── */
(function initContactForm() {
    var form = document.querySelector('.contact-form-wrap form');
    if (!form) return;

    form.addEventListener('submit', function (e) {
        var valid = true;

        form.querySelectorAll('[required]').forEach(function (field) {
            field.style.borderBottomColor = '';   // reset
            if (!field.value.trim()) {
                field.style.borderBottomColor = '#c0392b';
                valid = false;
            }
        });

        if (!valid) {
            e.preventDefault();
            var first = form.querySelector('[required]:invalid, [required][style*="c0392b"]');
            if (first) first.focus();
        }
    });
}());