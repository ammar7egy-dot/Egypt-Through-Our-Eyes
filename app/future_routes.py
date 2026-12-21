from flask import render_template, abort

from app.data.future import FUTURE_SECTIONS
from app.data.future_info import FUTURE_INFO


def register_future_routes(app):

    @app.route("/future")
    def future_home():
        return render_template(
            "sections/future.html",
            active_page="future",
            sections=FUTURE_SECTIONS
        )

    @app.route("/future/<category_id>")
    def future_category(category_id):

        section = next(
            (
                item for item in FUTURE_SECTIONS
                if item["id"] == category_id
            ),
            None
        )

        if section is None:
            abort(404)

        category = FUTURE_INFO.get(category_id)

        if category is None:
            abort(404)

        return render_template(
            "sections/future_category.html",
            active_page="future",
            section=section,
            category=category
        )

    @app.route("/future/<category_id>/<project_id>")
    def future_page(category_id, project_id):

        section = next(
            (
                item for item in FUTURE_SECTIONS
                if item["id"] == category_id
            ),
            None
        )

        if section is None:
            abort(404)

        category = FUTURE_INFO.get(category_id)

        if category is None:
            abort(404)

        project = next(
            (
                item for item in category.get("projects", [])
                if item["id"] == project_id
            ),
            None
        )

        if project is None:
            abort(404)

        return render_template(
            "sections/future_page.html",
            active_page="future",
            section=section,
            category=category,
            project=project
        )