const animated = document.querySelectorAll(".fade-in, .slide-up");

window.addEventListener("scroll", () => {
    animated.forEach(el => {
        const top = el.getBoundingClientRect().top;
        if (top < window.innerHeight - 100) {
            el.style.opacity = "1";
        }
    });
});
