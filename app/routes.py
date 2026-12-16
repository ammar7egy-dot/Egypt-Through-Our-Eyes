
from flask import render_template, abort

from app.data.governorates import GOVERNORATES
from app.data.governorates_info import GOVERNORATE_DETAILS


def register_routes(app):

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
