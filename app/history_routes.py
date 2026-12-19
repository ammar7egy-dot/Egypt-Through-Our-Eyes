
from flask import render_template, abort

from app.data.history import (
    HISTORY_SECTIONS,
    HISTORY_ERAS_COUNT
)
from app.data.history_info import HISTORY_INFO


def register_history_routes(app):

    @app.route("/history")
    def history_home():
        return render_template(
            "sections/history.html",
            active_page="history",
            sections=HISTORY_SECTIONS,
            eras_count=HISTORY_ERAS_COUNT
        )

    @app.route("/history/<era_slug>")
    def history_era(era_slug):

        era_info = HISTORY_INFO.get(era_slug)

        if not era_info:
            abort(404)

        section_name = next(
            (
                section["name"]
                for section in HISTORY_SECTIONS
                if any(era[1] == era_slug for era in section["eras"])
            ),
            None
        )

        if section_name is None:
            abort(404)

        return render_template(
            "sections/history_era.html",
            active_page="history",
            era=era_info,
            section_name=section_name
        )
