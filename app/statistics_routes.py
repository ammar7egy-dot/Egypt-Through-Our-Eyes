
from flask import render_template

from app.data.statistics import STATISTICS_SECTIONS
from app.data.statistics_info import STATISTICS_INFO

from app.data.statistics_governorates_info import (
    GOVERNORATES_AREAS,
    STATISTICS_GOVERNORATES_YEAR,
    STATISTICS_GOVERNORATES_SOURCE,
    STATISTICS_GOVERNORATES_SOURCE_URL,
)

from app.data.statistics_governorates_population_info import (
    GOVERNORATES_POPULATION,
    GOVERNORATES_POPULATION_YEAR,
    GOVERNORATES_POPULATION_SOURCE,
    GOVERNORATES_POPULATION_SOURCE_URL,
)


def register_statistics_routes(app):

    @app.route("/statistics")
    def statistics():

        sections = []

        for section in STATISTICS_SECTIONS:
            section_data = section.copy()
            section_data["metrics"] = STATISTICS_INFO.get(
                section["id"], []
            )
            sections.append(section_data)

        return render_template(
            "sections/statistics.html",
            active_page="statistics",
            sections=sections,
        )

    @app.route("/statistics/governorates")
    def statistics_governorates():

        governorates = sorted(
            GOVERNORATES_AREAS,
            key=lambda item: item["area"],
            reverse=True,
        )

        return render_template(
            "sections/statistics_governorates.html",
            active_page="statistics",
            governorates=governorates,
            year=STATISTICS_GOVERNORATES_YEAR,
            source=STATISTICS_GOVERNORATES_SOURCE,
            source_url=STATISTICS_GOVERNORATES_SOURCE_URL,
            title="مساحات محافظات مصر",
            heading="المساحة الكلية للمحافظات",
            description="27 محافظة مرتبة حسب المساحة.",
            value_key="area",
            unit="كم²",
        )

    @app.route("/statistics/governorates/population")
    def statistics_governorates_population():

        governorates = sorted(
            GOVERNORATES_POPULATION,
            key=lambda item: item["population"],
            reverse=True,
        )

        return render_template(
            "sections/statistics_governorate_population.html",
            active_page="statistics",
            governorates=governorates,
            year=GOVERNORATES_POPULATION_YEAR,
            source=GOVERNORATES_POPULATION_SOURCE,
            source_url=GOVERNORATES_POPULATION_SOURCE_URL,
        )
