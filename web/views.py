from duck.shortcuts import render, to_response
from duck.views import View
from ui.pages.home import HomePage


class HomeView(View):
    def run(self):
        # Return component as HTTP response
        page = HomePage(self.request)
        return to_response(page)


async def home_view(request):
    return render(HomeView, HomePage)
