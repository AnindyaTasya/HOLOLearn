
/* =========================================
   HOLOLEARN — MAIN JAVASCRIPT
========================================= */

// MOBILE NAVIGATION
const menuToggle = document.getElementById("menuToggle");
const navLinks = document.querySelector(".nav-links");

if (menuToggle && navLinks) {
    menuToggle.addEventListener("click", () => {
        navLinks.classList.toggle("show");

        menuToggle.textContent =
            navLinks.classList.contains("show") ? "✕" : "☰";
    });
}

// BACKGROUND TWINKLING STARS
const starField = document.getElementById("starField");

if (starField) {
    const numberOfStars = window.innerWidth < 600 ? 45 : 90;

    for (let i = 0; i < numberOfStars; i++) {
        const star = document.createElement("span");

        star.classList.add("background-star");

        star.style.left = `${Math.random() * 100}%`;
        star.style.top = `${Math.random() * 100}%`;

        const size = Math.random() * 2 + 1;

        star.style.width = `${size}px`;
        star.style.height = `${size}px`;

        star.style.animationDelay = `${Math.random() * 4}s`;
        star.style.animationDuration = `${2 + Math.random() * 3}s`;

        starField.appendChild(star);
    }
}

// ORGAN HOVER INTERACTION
const organs = document.querySelectorAll(".organ");

organs.forEach((organ) => {
    organ.addEventListener("mouseenter", () => {
        organ.style.zIndex = "12";
    });

    organ.addEventListener("mouseleave", () => {
        organ.style.zIndex = "5";
    });
});

// CLOSE MOBILE MENU AFTER NAVIGATION
document.querySelectorAll(".nav-links a").forEach((link) => {
    link.addEventListener("click", () => {
        if (navLinks) {
            navLinks.classList.remove("show");
        }

        if (menuToggle) {
            menuToggle.textContent = "☰";
        }
    });
});
