"""blueprint `dashboard` created on Tue, 11 Aug 2026 00:18:24 GMT"""

from duck.routes import Blueprint
from duck.urls import path

from . import views

DashboardBlueprint = Blueprint(
    location=__file__,
    name="dashboard",
    urlpatterns=[
        path(
            "/user",
            views.user_dashboard,
            name="user",
            methods=["GET"],
        ),
    ],
    prepend_name_to_urls=True,
    static_dir="ui/static",
    template_dir="ui/templates",
    enable_static_dir=True,
    enable_template_dir=True,
)
