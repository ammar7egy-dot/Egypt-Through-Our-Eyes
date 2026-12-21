
document.addEventListener("DOMContentLoaded", () => {
    const unitToggle = document.getElementById("unitToggle");
    const unitPanel = document.getElementById("unitPanel");
    const areaUnit = document.getElementById("areaUnit");

    if (!unitToggle || !unitPanel || !areaUnit) return;

    // فتح وإغلاق قائمة الوحدات
    unitToggle.addEventListener("click", () => {
        const isOpen = !unitPanel.hidden;

        unitPanel.hidden = isOpen;
        unitToggle.setAttribute("aria-expanded", String(!isOpen));
    });

    // تنسيق الأرقام
    const formatNumber = (number) => {
        return new Intl.NumberFormat("en-US", {
            maximumFractionDigits: 2
        }).format(number);
    };

    // معاملات التحويل من كيلومتر مربع
    const conversions = {
        km2: {
            factor: 1,
            label: "كم²"
        },
        mile2: {
            factor: 0.386102159,
            label: "ميل²"
        },
        hectare: {
            factor: 100,
            label: "هكتار"
        },
        feddan: {
            factor: 238.095238,
            label: "فدان"
        }
    };

    // تحديث بطاقات المساحات
    const updateAreaUnits = () => {
        const conversion = conversions[areaUnit.value];

        if (!conversion) return;

        const cards = document.querySelectorAll(
            '.statistics-card[data-kind="area"], ' +
            '.statistics-governorate-card[data-kind="area"]'
        );

        cards.forEach(card => {
            const valueElement = card.querySelector(".statistics-value");
            const unitElement = card.querySelector(".statistics-unit");

            if (!valueElement || !unitElement) return;

            const baseValue = Number(card.dataset.baseValue);

            if (!Number.isFinite(baseValue)) return;

            // الفدان مخصص للمساحات الزراعية فقط
            const isAgricultural =
                card.dataset.agricultural === "true";

            if (areaUnit.value === "feddan" && !isAgricultural) {
                valueElement.textContent = formatNumber(baseValue);
                unitElement.textContent = "كم²";
                return;
            }

            const convertedValue =
                baseValue * conversion.factor;

            valueElement.textContent = formatNumber(convertedValue);
            unitElement.textContent = conversion.label;
        });
    };

    areaUnit.addEventListener("change", updateAreaUnits);

    // تطبيق الوحدة المختارة عند تحميل الصفحة
    updateAreaUnits();
});
