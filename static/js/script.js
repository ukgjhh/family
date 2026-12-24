document.addEventListener("DOMContentLoaded", function () {

    // Remove unwanted welcome popup
    // No alert messages are required.

    // Navigation links
    const navigationLinks = {
        home: "/",
        features: "/features",
        schemes: "/schemes",
        eligibility: "/eligibility",
        about: "/about"
    };

    // Connect navigation buttons
    document.querySelectorAll("[data-page]").forEach(function (button) {
        button.addEventListener("click", function () {
            const page = button.dataset.page;

            if (navigationLinks[page]) {
                window.location.href = navigationLinks[page];
            }
        });
    });

    // Connect Explore Schemes button
    document.querySelectorAll(".explore-schemes").forEach(function (button) {
        button.addEventListener("click", function () {
            window.location.href = "/schemes";
        });
    });

    // Connect Eligibility button
    document.querySelectorAll(".eligibility-button").forEach(function (button) {
        button.addEventListener("click", function () {
            window.location.href = "/eligibility";
        });
    });

});
