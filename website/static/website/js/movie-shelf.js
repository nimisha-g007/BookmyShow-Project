(() => {
    const shelf = document.querySelector('[data-movie-shelf]');
    const track = shelf.querySelector('[data-movie-track]');
    const previous = shelf.querySelector('[data-movie-prev]');
    const next = shelf.querySelector('[data-movie-next]');
    const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)');

    function updateArrows() {
        const end = track.scrollWidth - track.clientWidth;
        previous.hidden = track.scrollLeft <= 1;
        next.hidden = track.scrollLeft >= end - 1;
    }

    function scrollMovies(direction) {
        const card = track.querySelector('.movie-card');
        if (!card) return;
        const gap = parseFloat(getComputedStyle(track).columnGap);
        const step = card.getBoundingClientRect().width + gap;
        const visibleCards = Math.max(1, Math.floor((track.clientWidth + gap + 1) / step));
        track.scrollBy({
            left: direction * visibleCards * step,
            behavior: reducedMotion.matches ? 'auto' : 'smooth',
        });
    }

    previous.addEventListener('click', () => scrollMovies(-1));
    next.addEventListener('click', () => scrollMovies(1));
    track.addEventListener('scroll', updateArrows, {passive: true});
    new ResizeObserver(updateArrows).observe(track);
    updateArrows();
})();
