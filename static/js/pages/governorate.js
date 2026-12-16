
document.addEventListener("DOMContentLoaded", () => {
    const modal = document.getElementById("landmarkModal");

    if (!modal) {
        return;
    }

    const modalImage = document.getElementById("landmarkModalImage");
    const modalTitle = document.getElementById("landmarkModalTitle");
    const modalDescription = document.getElementById("landmarkModalDescription");
    const modalDetails = document.getElementById("landmarkModalDetails");
    const wikipediaLink = document.getElementById("landmarkWikipedia");
    const closeButton = document.getElementById("landmarkModalClose");
    const backdrop = modal.querySelector("[data-close-modal]");

    if (
        !modalImage ||
        !modalTitle ||
        !modalDescription ||
        !modalDetails ||
        !wikipediaLink ||
        !closeButton ||
        !backdrop
    ) {
        return;
    }

    let previousButton = null;

    function openLandmark(button) {
        previousButton = button;

        modalTitle.textContent = button.dataset.title || "";
        modalDescription.textContent = button.dataset.description || "";
        modalDetails.textContent = button.dataset.details || "";

        modalImage.src = button.dataset.image || "";
        modalImage.alt = button.dataset.title || "";

        const wikipedia = button.dataset.wikipedia;

        if (wikipedia) {
            wikipediaLink.href = wikipedia;
            wikipediaLink.hidden = false;
        } else {
            wikipediaLink.removeAttribute("href");
            wikipediaLink.hidden = true;
        }

        modal.hidden = false;
        document.body.style.overflow = "hidden";
        closeButton.focus();
    }

    function closeLandmark() {
        if (modal.hidden) {
            return;
        }

        modal.hidden = true;
        modalImage.src = "";
        document.body.style.overflow = "";

        if (previousButton) {
            previousButton.focus();
            previousButton = null;
        }
    }

    document.querySelectorAll(".gallery-open-button").forEach((button) => {
        button.addEventListener("click", () => {
            openLandmark(button);
        });
    });

    closeButton.addEventListener("click", closeLandmark);
    backdrop.addEventListener("click", closeLandmark);

    document.addEventListener("keydown", (event) => {
        if (event.key === "Escape" && !modal.hidden) {
            closeLandmark();
        }
    });
});
