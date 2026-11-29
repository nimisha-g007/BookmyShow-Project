(() => {
    const picker = document.querySelector('[data-seat-picker]');
    const total = picker.querySelector('[data-seat-total]');
    const seats = [...picker.querySelectorAll('[name="seats"]:not(:disabled)')];
    const price = Number(picker.dataset.price);
    const limit = Number(picker.dataset.limit);
    const formatter = new Intl.NumberFormat('en-IN');

    function updateTotal() {
        const count = seats.filter(seat => seat.checked).length;
        total.textContent = `${count} ${count === 1 ? 'seat' : 'seats'} · ₹${formatter.format(count * price)}`;
        for (const seat of seats) {
            seat.disabled = count >= limit && !seat.checked;
        }
    }

    picker.addEventListener('change', updateTotal);
    window.addEventListener('pageshow', updateTotal);
    updateTotal();
})();
