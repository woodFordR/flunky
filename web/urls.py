from duck.contrib.websockets import WebSocketView
from duck.urls import path
from views import HomeView, user_dashboard


class SomeWebSocket(WebSocketView):
    async def on_receive(self, data: bytes, opcode):
        # Do something with the data
        await self.send_text("Some text")
        # Available send methods:
        #   send_text, send_json, send_binary, send_text, send_ping, send_pong & send_close


urlpatterns = [
    path("/", HomeView, name="home", methods=["GET"]),
    path("/some_endpoint", SomeWebSocket, name="some_ws_endpoint"),
    path("/user/<user_id>/dashboard", user_dashboard, name="dashboard"),
]
