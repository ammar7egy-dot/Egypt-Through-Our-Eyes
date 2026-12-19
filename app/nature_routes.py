
from flask import render_template, abort

from app.data.nature import (
    NATURE_CATEGORIES,
    NATURE_REGIONS,
    get_nature_category,
    get_nature_region,
    get_nature_places_info,
)


def register_nature_routes(app):

    @app.route("/nature")
    def nature_home():
        return render_template(
            "sections/nature.html",
            active_page="explore",
            categories=NATURE_CATEGORIES,
        )

    @app.route("/nature/<category_slug>")
    def nature_category(category_slug):
        category = get_nature_category(category_slug)

        if category is None:
            abort(404)

        regions = []

        for region in NATURE_REGIONS:
            places = category["regions"].get(region["slug"], [])

            regions.append({
                **region,
                "places_count": len(places),
            })

        return render_template(
            "sections/nature_category.html",
            active_page="explore",
            category=category,
            regions=regions,
        )

    @app.route("/nature/<category_slug>/<region_slug>")
    def nature_region(category_slug, region_slug):
        category = get_nature_category(category_slug)
        region = get_nature_region(region_slug)

        if category is None or region is None:
            abort(404)

        basic_places = category["regions"].get(region_slug)

        if basic_places is None:
            abort(404)

        detailed_places = get_nature_places_info(
            category_slug,
            region_slug,
        )

        details_by_name = {
            place["name"]: place
            for place in detailed_places
        }

        places = []

        for basic_place in basic_places:
            place_name = basic_place["name"]

            place_data = {
                **basic_place,
                **details_by_name.get(place_name, {}),
            }

            places.append(place_data)

        return render_template(
            "sections/nature_region.html",
            active_page="explore",
            category=category,
            region=region,
            places=places,
        )

    @app.route(
        "/nature/<category_slug>/<region_slug>/<place_slug>"
    )
    def nature_place(category_slug, region_slug, place_slug):
        category = get_nature_category(category_slug)
        region = get_nature_region(region_slug)

        if category is None or region is None:
            abort(404)

        basic_places = category["regions"].get(region_slug)

        if basic_places is None:
            abort(404)

        detailed_places = get_nature_places_info(
            category_slug,
            region_slug,
        )

        details_by_name = {
            place["name"]: place
            for place in detailed_places
        }

        selected_place = None

        for basic_place in basic_places:
            place_details = details_by_name.get(
                basic_place["name"],
                {},
            )

            current_slug = place_details.get(
                "slug",
                basic_place.get("slug"),
            )

            if current_slug == place_slug:
                selected_place = {
                    **basic_place,
                    **place_details,
                }
                break

        if selected_place is None:
            abort(404)

        return render_template(
            "sections/nature_place.html",
            active_page="explore",
            category=category,
            region=region,
            place=selected_place,
        )
