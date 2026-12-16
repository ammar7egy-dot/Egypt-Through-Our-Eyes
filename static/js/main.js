
const themeToggle = document.getElementById("themeToggle");

function applyTheme(theme) {
    document.documentElement.dataset.theme = theme;

    if (themeToggle) {
        themeToggle.textContent = theme === "dark" ? "☼" : "☾";
    }
}

const savedTheme = localStorage.getItem("egypt-theme") || "dark";
applyTheme(savedTheme);

if (themeToggle) {
    themeToggle.addEventListener("click", function () {
        const currentTheme = document.documentElement.dataset.theme;
        const nextTheme = currentTheme === "dark" ? "light" : "dark";

        localStorage.setItem("egypt-theme", nextTheme);
        applyTheme(nextTheme);
    });
}
