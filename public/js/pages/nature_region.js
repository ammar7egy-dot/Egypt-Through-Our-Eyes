
document.addEventListener("DOMContentLoaded", () => {
    const modal = document.getElementById("naturePlaceModal");
    const closeButton = document.getElementById("naturePlaceModalClose");

    const modalImage = document.getElementById("naturePlaceModalImage");
    const modalTitle = document.getElementById("naturePlaceModalTitle");
    const modalLocation = document.getElementById("naturePlaceModalLocation");
    const modalDescription = document.getElementById("naturePlaceModalDescription");

    const featuresSection = document.getElementById("naturePlaceModalFeatures");
    const featuresList = document.getElementById("naturePlaceModalFeaturesList");

    if (
        !modal ||
        !closeButton ||
        !modalImage ||
        !modalTitle ||
        !modalLocation ||
        !modalDescription ||
        !featuresSection ||
        !featuresList
    ) {
        return;
    }

    let previousButton = null;
    let previousOverflow = "";

    function openModal(button) {
        previousButton = button;
        previousOverflow = document.body.style.overflow;

        modalTitle.textContent = button.dataset.name || "";
        modalLocation.textContent = button.dataset.location || "";
        modalDescription.textContent = button.dataset.description || "";

        const image = button.dataset.image || "";

        modalImage.src = image;
        modalImage.alt = button.dataset.name || "";

        modalImage.hidden = !image;

        featuresList.replaceChildren();

        let features = [];

        try {
            features = JSON.parse(button.dataset.features || "[]");
        } catch (error) {
            features = [];
        }

        if (Array.isArray(features) && features.length > 0) {
            features.forEach((feature) => {
                const item = document.createElement("li");
                item.textContent = String(feature);
                featuresList.appendChild(item);
            });

            featuresSection.hidden = false;
        } else {
            featuresSection.hidden = true;
        }

        modal.hidden = false;
        document.body.style.overflow = "hidden";

        closeButton.focus();
    }

    function closeModal() {
        if (modal.hidden) return;

        modal.hidden = true;
        document.body.style.overflow = previousOverflow;

        if (previousButton) {
            previousButton.focus();
            previousButton = null;
        }
    }

    document.querySelectorAll(".nature-place-open-button").forEach((button) => {
        button.addEventListener("click", () => {
            openModal(button);
        });
    });

    closeButton.addEventListener("click", closeModal);

    modal.querySelectorAll("[data-close-nature-modal]").forEach((element) => {
        element.addEventListener("click", closeModal);
    });

    document.addEventListener("keydown", (event) => {
        if (event.key === "Escape" && !modal.hidden) {
            closeModal();
        }
    });

    modalImage.addEventListener("error", () => {
        modalImage.hidden = true;
    });
});
