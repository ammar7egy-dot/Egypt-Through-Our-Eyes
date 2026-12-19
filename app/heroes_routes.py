
from flask import abort, render_template

from app.data.heroes import (
    HEROES_CATEGORIES,
    HEROES_PER_CATEGORY,
    HEROES_TOTAL
)

from app.data.heroes_info import HEROES_INFO


def register_heroes_routes(app):

    @app.route("/heroes")
    def heroes_home():
        return render_template(
            "sections/heroes.html",
            active_page="heroes",
            categories=HEROES_CATEGORIES,
            heroes_total=HEROES_TOTAL
        )

    @app.route("/heroes/<category_slug>")
    def heroes_category(category_slug):
        category = next(
            (
                item for item in HEROES_CATEGORIES
                if item["slug"] == category_slug
            ),
            None
        )

        category_info = HEROES_INFO.get(category_slug)

        if category is None or category_info is None:
            abort(404)

        category = {
            **category,
            "name": category_info["name"],
            "description": category_info["description"]
        }

        return render_template(
            "sections/heroes_category.html",
            active_page="heroes",
            category=category,
            heroes_per_category=HEROES_PER_CATEGORY,
            heroes=category_info["heroes"]
        )

    @app.route("/hero/<hero_slug>")
    def hero_page(hero_slug):

        for category_slug, category_info in HEROES_INFO.items():
            hero = next(
                (
                    item for item in category_info["heroes"]
                    if item["slug"] == hero_slug
                ),
                None
            )

            if hero:
                category = next(
                    (
                        item for item in HEROES_CATEGORIES
                        if item["slug"] == category_slug
                    ),
                    None
                )

                if category is None:
                    abort(404)

                category = {
                    **category,
                    "name": category_info["name"],
                    "description": category_info["description"]
                }

                return render_template(
                    "sections/hero_page.html",
                    active_page="heroes",
                    hero=hero,
                    category=category
                )

        abort(404)
