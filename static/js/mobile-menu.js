/* =========================================
   NATURE MATTERS
   MOBILE MENU - VERSION 1.0
   Alev Tansel
   ========================================= */

document.addEventListener("DOMContentLoaded", function () {

    const menuButton = document.getElementById("mobileMenuButton");
    const mobileMenu = document.getElementById("mobileMenu");
    const mobileScreen = window.matchMedia("(max-width: 768px)");

    if (!menuButton || !mobileMenu) return;

    const menuIcon = menuButton.querySelector("i");

    function openMenu() {

        mobileMenu.hidden = false;

        menuButton.setAttribute("aria-expanded", "true");
        menuButton.setAttribute("aria-label", "Close menu");

        menuIcon.className = "fa-solid fa-xmark";

        document.body.classList.add("mobile-menu-open");

    }

    function closeMenu() {

        mobileMenu.hidden = true;

        menuButton.setAttribute("aria-expanded", "false");
        menuButton.setAttribute("aria-label", "Open menu");

        menuIcon.className = "fa-solid fa-bars";

        document.body.classList.remove("mobile-menu-open");

    }

    function updateScreen() {

        closeMenu();

        menuButton.hidden = !mobileScreen.matches;

        document.body.classList.toggle(
            "mobile-ready",
            mobileScreen.matches
        );

    }

    menuButton.addEventListener("click", function () {

        if (mobileMenu.hidden) {
            openMenu();
        } else {
            closeMenu();
        }

    });

    mobileMenu.querySelectorAll("a").forEach(function (link) {

        link.addEventListener("click", closeMenu);

    });

    document.addEventListener("keydown", function (event) {

        if (event.key === "Escape" && !mobileMenu.hidden) {
            closeMenu();
            menuButton.focus();
        }

    });

    mobileScreen.addEventListener("change", updateScreen);

    updateScreen();

});