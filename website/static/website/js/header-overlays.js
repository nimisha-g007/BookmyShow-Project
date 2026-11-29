(() => {
    const overlays = [...document.querySelectorAll('[data-overlay]')];
    const triggers = [...document.querySelectorAll('[data-open-location], [data-open-drawer]')];
    let activeOverlay = null;
    let activeTrigger = null;

    const closeOverlay = (overlay = activeOverlay, restoreFocus = true) => {
        if (!overlay || overlay.hidden) return;
        overlay.hidden = true;
        if (activeTrigger) activeTrigger.setAttribute('aria-expanded', 'false');
        document.body.classList.remove('header-overlay-open');
        const previousTrigger = activeTrigger;
        activeOverlay = null;
        activeTrigger = null;
        if (restoreFocus && previousTrigger) previousTrigger.focus();
    };

    const openOverlay = (overlay, trigger) => {
        if (activeOverlay && activeOverlay !== overlay) closeOverlay(activeOverlay, false);
        if (!overlay) return;
        if (overlay === activeOverlay && !overlay.hidden) {
            closeOverlay(overlay);
            return;
        }
        activeOverlay = overlay;
        activeTrigger = trigger;
        overlay.hidden = false;
        trigger.setAttribute('aria-expanded', 'true');
        document.body.classList.add('header-overlay-open');
        const dialog = overlay.querySelector('[role="dialog"]');
        if (dialog) requestAnimationFrame(() => dialog.focus());
    };

    const locationTrigger = document.querySelector('[data-open-location]');
    const cityOptions = [...document.querySelectorAll('.city-option')];
    const citySearch = document.querySelector('.city-search input');
    const cityStorageKey = 'bookmyshow-selected-city';
    const availableCities = cityOptions.map((option) => option.textContent.trim());
    document.querySelector('.city-grid')?.setAttribute('role', 'listbox');

    const setCity = (city, persist = true) => {
        if (!availableCities.includes(city)) return;
        cityOptions.forEach((option) => {
            const selected = option.textContent.trim() === city;
            option.classList.toggle('selected', selected);
            option.setAttribute('aria-selected', String(selected));
            if (selected) option.setAttribute('aria-current', 'true');
            else option.removeAttribute('aria-current');
        });

        if (locationTrigger) {
            const cityText = [...locationTrigger.childNodes].find(
                (node) => node.nodeType === Node.TEXT_NODE && node.textContent.trim()
            );
            if (cityText) cityText.textContent = city;
        }

        if (persist) {
            try { localStorage.setItem(cityStorageKey, city); } catch (_) { /* Storage may be disabled. */ }
        }
    };

    cityOptions.forEach((option) => {
        option.setAttribute('role', 'option');
        option.setAttribute('tabindex', '0');
        option.style.cursor = 'pointer';
        option.addEventListener('click', () => {
            setCity(option.textContent.trim());
            closeOverlay(document.getElementById('location-modal'));
        });
        option.addEventListener('keydown', (event) => {
            if (event.key === 'Enter' || event.key === ' ') {
                event.preventDefault();
                option.click();
            }
        });
    });

    if (citySearch) {
        citySearch.addEventListener('input', () => {
            const query = citySearch.value.trim().toLocaleLowerCase();
            cityOptions.forEach((option) => {
                option.hidden = !option.textContent.trim().toLocaleLowerCase().includes(query);
            });
        });
    }

    if (cityOptions.length) {
        const currentCity = (() => {
            try { return localStorage.getItem(cityStorageKey); } catch (_) { return null; }
        })();
        const initiallySelected = cityOptions.find((option) => option.classList.contains('selected'));
        setCity(availableCities.includes(currentCity) ? currentCity : (initiallySelected?.textContent.trim() || availableCities[0]), false);
    }

    triggers.forEach((trigger) => {
        trigger.addEventListener('click', () => {
            const overlayId = trigger.hasAttribute('data-open-location') ? 'location-modal' : 'site-drawer';
            openOverlay(document.getElementById(overlayId), trigger);
        });
    });

    overlays.forEach((overlay) => {
        overlay.addEventListener('click', (event) => {
            if (event.target === overlay) closeOverlay(overlay);
        });
        overlay.querySelectorAll('[data-close-overlay]').forEach((button) => {
            button.addEventListener('click', () => closeOverlay(overlay));
        });
        overlay.querySelector('[data-login-link]')?.addEventListener('click', () => {
            closeOverlay(overlay, false);
        });
    });

    document.addEventListener('keydown', (event) => {
        if (event.key === 'Escape' && activeOverlay) closeOverlay(activeOverlay);
    });
})();
