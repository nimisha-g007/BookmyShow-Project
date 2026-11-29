const carousel = document.querySelector('[data-carousel]');
const slides = [...carousel.querySelectorAll('[data-slide]')];
const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)');

let current = 0;
let timer;

function showSlide(index) {
    const outgoing = current;
    current = (index + slides.length) % slides.length;
    const previous = (current + slides.length - 1) % slides.length;
    const next = (current + 1) % slides.length;

    slides.forEach((slide, i) => {
        const active = i === current;
        slide.classList.toggle('is-moving', active || i === outgoing);
        slide.classList.toggle('is-current', active);
        slide.classList.toggle('is-before', i === previous && i !== next);
        slide.classList.toggle('is-after', i === next);
        slide.hidden = !active;
        slide.inert = !active;
        if (active) {
            slide.removeAttribute('aria-hidden');
        } else {
            slide.setAttribute('aria-hidden', 'true');
        }
    });
}

function scheduleRotation() {
    window.clearTimeout(timer);
    if (!reduceMotion.matches && !document.hidden) {
        timer = window.setTimeout(() => {
            showSlide(current + 1);
            scheduleRotation();
        }, 2500);
    }
}

function goTo(index) {
    showSlide(index);
    scheduleRotation();
}

carousel.querySelector('[data-prev]').addEventListener('click', () => goTo(current - 1));
carousel.querySelector('[data-next]').addEventListener('click', () => goTo(current + 1));

carousel.addEventListener('keydown', (event) => {
    if (event.key !== 'ArrowLeft' && event.key !== 'ArrowRight') return;
    event.preventDefault();
    goTo(current + (event.key === 'ArrowRight' ? 1 : -1));
});

document.addEventListener('visibilitychange', scheduleRotation);
reduceMotion.addEventListener('change', scheduleRotation);

showSlide(0);
carousel.querySelector('[data-controls]').hidden = false;
carousel.classList.add('is-ready');
scheduleRotation();
