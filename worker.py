from flask import Response, request
from pyodide.ffi import run_sync
from workers import wsgi

from app import create_app


app = create_app(use_static=False)


@app.get("/static/<path:filename>", endpoint="static")
def serve_static(filename):
    assets = request.environ["workers.env"].ASSETS

    asset_response = run_sync(
        assets.fetch(f"https://assets.local/static/{filename}")
    )

    body = run_sync(asset_response.bytes())

    return Response(
        body,
        status=asset_response.status,
        headers=asset_response.headers
    )


Default = wsgi.entrypoint(app)