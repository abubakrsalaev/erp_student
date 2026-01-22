document.querySelectorAll('.btn').forEach(btn => {
    btn.addEventListener('mouseenter', () => btn.classList.add('hover'));
    btn.addEventListener('mouseleave', () => btn.classList.remove('hover'));
});