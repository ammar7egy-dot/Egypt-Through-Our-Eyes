
const appLayout = document.getElementById("appLayout");
const sidebar = document.getElementById("sidebar");
const sidebarToggle = document.getElementById("sidebarToggle");
const mobileOverlay = document.getElementById("mobileOverlay");

sidebarToggle.addEventListener("click", function () {
    if (window.innerWidth <= 850) {
        sidebar.classList.toggle("mobile-open");
        mobileOverlay.classList.toggle("active");
    } else {
        appLayout.classList.toggle("sidebar-collapsed");
    }
});

mobileOverlay.addEventListener("click", function () {
    sidebar.classList.remove("mobile-open");
    mobileOverlay.classList.remove("active");
});
