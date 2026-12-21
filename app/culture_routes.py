from flask import render_template, abort

from app.data.culture import CULTURE_SECTIONS
from app.data.culture_info import (
    CULTURE_INFO,
    EGYPTIAN_DIALECTS
)


def register_culture_routes(app):

    @app.route("/culture")
    def culture_home():
        return render_template(
            "sections/culture.html",
            active_page="culture",
            sections=CULTURE_SECTIONS
        )

    @app.route("/culture/<category_id>")
    def culture_category(category_id):

        section = next(
            (
                item for item in CULTURE_SECTIONS
                if item["id"] == category_id
            ),
            None
        )

        if section is None:
            abort(404)

        category = CULTURE_INFO.get(category_id)

        if category is None:
            abort(404)

        return render_template(
            "sections/culture_category.html",
            active_page="culture",
            section=section,
            items=category.get("items", [])
        )

    @app.route("/culture/<category_id>/<place_id>")
    def culture_place(category_id, place_id):

        section = next(
            (
                item for item in CULTURE_SECTIONS
                if item["id"] == category_id
            ),
            None
        )

        if section is None:
            abort(404)

        category = CULTURE_INFO.get(category_id)

        if category is None:
            abort(404)

        place = next(
            (
                item for item in category.get("items", [])
                if item["id"] == place_id
            ),
            None
        )

        if place is None:
            abort(404)

        return render_template(
            "sections/culture_in_category.html",
            active_page="culture",
            section=section,
            place=place,
            EGYPTIAN_DIALECTS=EGYPTIAN_DIALECTS
        )

    @app.route("/culture/language/dialect/<dialect_id>")
    def culture_dialect(dialect_id):

        dialect = next(
            (
                item for item in EGYPTIAN_DIALECTS
                if item["id"] == dialect_id
            ),
            None
        )

        if dialect is None:
            abort(404)

        section = next(
            (
                item for item in CULTURE_SECTIONS
                if item["id"] == "language"
            ),
            None
        )

        if section is None:
            abort(404)

        return render_template(
            "sections/dialect.html",
            active_page="culture",
            section=section,
            dialect=dialect
        )