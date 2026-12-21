
from flask import render_template, abort

from app.data.governorates import GOVERNORATES
from app.data.governorates_info import GOVERNORATE_DETAILS
from app.data.regions import REGIONS_INFO
from app.data.regions_info import REGION_DETAILS
from app.data.tourist_attractions import TOURIST_ATTRACTIONS

from app.nature_routes import register_nature_routes
from app.history_routes import register_history_routes
from app.heroes_routes import register_heroes_routes
from app.statistics_routes import register_statistics_routes
from app.culture_routes import register_culture_routes
from app.future_routes import register_future_routes

def register_routes(app):

    def get_regions():
        regions = []

        for region_name, region_info in REGIONS_INFO.items():
            region_governorates = [
                governorate
                for governorate in GOVERNORATES
                if governorate["region"] == region_name
            ]

            regions.append({
                "name": region_name,
                "slug": region_info["slug"],
                "intro": region_info["intro"],
                "description": region_info["description"],
                "governorates": region_governorates,
                "governorates_count": len(region_governorates)
            })

        return regions

    @app.route("/")
    def home():
        return render_template(
            "index.html",
            active_page="home"
        )

    @app.route("/explore")
    def explore():
        return render_template(
            "sections/explore.html",
            active_page="explore",
            governorates=GOVERNORATES
        )

    @app.route("/about")
    def about():
        return render_template(
            "sections/about.html",
            active_page="about"
        )

    @app.route("/governorates/<int:governorate_id>")
    def governorate_detail(governorate_id):

        governorate = next(
            (
                item for item in GOVERNORATES
                if item["id"] == governorate_id
            ),
            None
        )

        if governorate is None:
            abort(404)

        details = GOVERNORATE_DETAILS.get(governorate_id)

        if details is None:
            details = {
                "intro": "نعمل على إعداد نبذة تعريفية عن هذه المحافظة.",
                "history": "سيُضاف تاريخ المحافظة ومعلوماتها قريبًا.",
                "location": "سيُضاف وصف موقع المحافظة قريبًا.",
                "landmarks": [],
                "famous_for": [],
                "gallery": [],
                "map": None
            }

        return render_template(
            "sections/governorate.html",
            active_page="explore",
            governorate=governorate,
            details=details
        )

    @app.route("/regions")
    def regions():
        return render_template(
            "sections/regions.html",
            active_page="explore",
            regions=get_regions()
        )

    @app.route("/regions/<slug>")
    def region_detail(slug):

        region = next(
            (
                item for item in get_regions()
                if item["slug"] == slug
            ),
            None
        )

        if region is None:
            abort(404)

        details = REGION_DETAILS.get(slug, {
            "intro": region["intro"],
            "history": "سيُضاف تاريخ الإقليم ومعلوماته قريبًا.",
            "location": "سيُضاف وصف الموقع الجغرافي للإقليم قريبًا.",
            "governorates": [],
            "landmarks": [],
            "famous_for": [],
            "gallery": [],
            "map": None
        })

        governorates_with_details = []

        for governorate in region["governorates"]:
            governorates_with_details.append({
                **governorate,
                "details": GOVERNORATE_DETAILS.get(
                    governorate["id"],
                    {}
                )
            })

        region["governorates"] = governorates_with_details

        return render_template(
            "sections/regions_info.html",
            active_page="explore",
            region=region,
            details=details
        )

    @app.route("/tourist-attractions")
    def tourist_attractions():
        return render_template(
            "sections/tourist_attractions.html",
            active_page="tourist_attractions",
            attractions=TOURIST_ATTRACTIONS
        )

    @app.route("/tourist-attractions/<int:attraction_id>")
    def tourist_attraction_detail(attraction_id):

        attraction = next(
            (
                item for item in TOURIST_ATTRACTIONS
                if item["id"] == attraction_id
            ),
            None
        )

        if attraction is None:
            abort(404)

        return render_template(
            "sections/tourist_attraction_detail.html",
            active_page="tourist_attractions",
            attraction=attraction
        )

    # Register additional sections.
    register_nature_routes(app)
    register_history_routes(app)
    register_heroes_routes(app)
    register_statistics_routes(app)
    register_culture_routes(app)
    register_future_routes(app)