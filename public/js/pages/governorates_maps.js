
document.addEventListener("DOMContentLoaded", () => {
    const mapElement = document.getElementById("governoratesMap");

    if (!mapElement) {
        return;
    }

    if (typeof L === "undefined") {
        console.error("Leaflet library is not loaded.");
        return;
    }

    let mapData;

    try {
        mapData = JSON.parse(mapElement.dataset.map);
    } catch (error) {
        console.error("Invalid map data:", error);
        return;
    }

    if (
        !mapData ||
        !Array.isArray(mapData.center) ||
        !Array.isArray(mapData.markers)
    ) {
        console.error("Map configuration is incomplete.");
        return;
    }

    // حفظ المركز ومستوى التكبير الأصليين
    const originalCenter = mapData.center;
    const originalZoom = mapData.zoom || 12;

    const map = L.map("governoratesMap").setView(
        originalCenter,
        originalZoom
    );

    // طبقة الخريطة
    L.tileLayer(
        "https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png",
        {
            attribution:
                '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors',
            maxZoom: 19
        }
    ).addTo(map);

    // إضافة علامات المعالم
    mapData.markers.forEach((marker) => {
        const coordinates = marker.coordinates || marker.coords;

        if (
            !marker.name ||
            !Array.isArray(coordinates) ||
            coordinates.length !== 2
        ) {
            console.warn("Invalid map marker:", marker);
            return;
        }

        const mapMarker = L.marker(coordinates).addTo(map);

        const popupContent = `
            <div class="map-popup">
                <h3>${escapeHTML(marker.name)}</h3>
                <p>${escapeHTML(marker.description || "")}</p>
            </div>
        `;

        mapMarker.bindPopup(popupContent);
    });

    // زر إعادة توسيط الخريطة
    const resetButton = document.getElementById("resetMapView");

    if (resetButton) {
        resetButton.addEventListener("click", () => {
            map.closePopup();

            map.setView(
                originalCenter,
                originalZoom,
                {
                    animate: true,
                    duration: 0.8
                }
            );
        });
    }

    // حماية النصوص داخل النوافذ المنبثقة
    function escapeHTML(value) {
        return String(value).replace(/[&<>"']/g, (character) => {
            const entities = {
                "&": "&amp;",
                "<": "&lt;",
                ">": "&gt;",
                '"': "&quot;",
                "'": "&#039;"
            };

            return entities[character];
        });
    }

    // تحديث حجم الخريطة عند تغيير حجم النافذة
    window.addEventListener("resize", () => {
        map.invalidateSize();
    });

    setTimeout(() => {
        map.invalidateSize();
    }, 200);
});
