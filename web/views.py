from duck.shortcuts import render, to_response
from duck.views import View
from ui.pages.home import HomePage


class HomeView(View):
    def run(self):
        """return component as HTTP response"""
        page = HomePage(self.request)
        return to_response(page)


def user_dashboard(request):
    """render dashboard view as ui template"""
    return render(request, "user-dashboard.j2", {})
