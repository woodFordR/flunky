from duck.shortcuts import to_response
from duck.views import View
from ui.pages.home import HomePage


class HomeView(View):
    def run(self):
        # Return component as HTTP response
        page = HomePage(self.request)
        return to_response(page)
