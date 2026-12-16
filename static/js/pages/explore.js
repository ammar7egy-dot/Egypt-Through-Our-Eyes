
const searchInput = document.getElementById("governorateSearch");
const regionFilter = document.getElementById("regionFilter");
const resetButton = document.getElementById("resetGovernorateFilters");

const governorateCards = document.querySelectorAll(".governorate-card");
const countElement = document.getElementById("governoratesCount");
const resultsElement = document.getElementById("governoratesResults");
const emptyElement = document.getElementById("governoratesEmpty");

function filterGovernorates() {
    const searchValue = searchInput.value.trim().toLowerCase();
    const selectedRegion = regionFilter.value;

    let visibleCount = 0;

    governorateCards.forEach((card) => {
        const name = card.dataset.name.toLowerCase();
        const capital = card.dataset.capital.toLowerCase();
        const region = card.dataset.region;

        const matchesSearch =
            name.includes(searchValue) ||
            capital.includes(searchValue);

        const matchesRegion =
            !selectedRegion || region === selectedRegion;

        const isVisible = matchesSearch && matchesRegion;

        card.hidden = !isVisible;

        if (isVisible) {
            visibleCount++;
        }
    });

    countElement.textContent = visibleCount;

    resultsElement.textContent =
        `تم العثور على ${visibleCount} محافظة.`;

    emptyElement.hidden = visibleCount !== 0;
}

searchInput.addEventListener("input", filterGovernorates);
regionFilter.addEventListener("change", filterGovernorates);

resetButton.addEventListener("click", () => {
    searchInput.value = "";
    regionFilter.value = "";
    filterGovernorates();
});

filterGovernorates();
