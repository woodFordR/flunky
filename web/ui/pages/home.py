from duck.html.components import to_component
from duck.html.components.button import Button
from duck.html.components.container import FlexContainer
from duck.html.components.duck import MadeWithDuck
from duck.html.components.image import Image
from duck.html.components.label import Label
from ui.pages.base import BasePage


class HomePage(BasePage):
    def on_create(self):
        super().on_create()
        self.set_author("AK")
        self.set_title("Home - Flunky")
        self.set_description("Flunky Welcome, a premier platform.")
        self.set_favicon("static/images/duck-logo.ico")
        self.set_opengraph(
            title="Home - Flunky",
            description="Flunky, a premier platform.",
            url="https://flunky.io",
            type="website",
            site_name="Flunky",
        )
        self.set_twitter_card(card="summary_large_image", title="Home - Flunky")
        self.set_json_ld(
            {
                "@context": "https://flunky.io",
                "@type": "WebSite",
                "url": "https://flunky.io",
                "name": "Flunky",
                "description": "Flunky Welcome, a premier platform.",
            }
        )
        self.style["font-family"] = "blinker-black;"
        self.set_title("Flunky")

    def build_page(self, container):
        # Initialize counter
        self.counter = 0

        def on_btn_click(btn, *_):
            self.counter += 1
            self.label.text = self.counter

        # Container for components alignment
        self.container = FlexContainer()
        self.container.style.update(
            {
                "gap": "30px;",
                "flex-direction": "column;",
                "align-items": "center;",
                "justify-content": "center;",
                "font-weight": "900;",
                "font-size": "2.4rem;",
                "padding": "0;",
            }
        )

        # Add heading
        self.heading = to_component(
            "🫟 Flunky 🪏", "h1", color="var(--text-primary)"
        )

        self.container.add_child(self.heading)

        # Add label showing live counter
        self.label = Label(text=self.counter)
        self.label.color = "var(--text-primary)"
        self.label.style["font-size"] = "1.5rem;"
        self.container.add_child(self.label)

        # Initialize button
        self.btn = Button(text="Increment")
        self.btn.color = "var(--text-primary)"
        self.btn.bg_color = "var(--accent-color)"
        self.btn.style.update(
            {"padding": "20px;", "font-size": "1.4rem;", "font-weight": "900;"}
        )

        # Bind button to increment counter
        self.btn.bind(
            "click",
            on_btn_click,
            update_targets=[self.label],
            update_self=False,
        )

        # Add button to container and container to shared page layout
        self.container.add_child(self.btn)

        # Add an Image
        self.image = Image(
            source="static/images/vball.jpg",
            alt="volleyball with friends",
            width="900px;",
            height="300px;",
        )
        self.image.style["padding"] = "20px;"
        self.container.add_child(self.image)

        # Add a MadeWithDuck for the bottom of Home
        self.made_with_duck = MadeWithDuck()

        self.made_with_duck.style["gap"] = "20px"
        self.made_with_duck.style["font-size"] = "1.6rem"
        self.made_with_duck.image.style["object-fit"] = "none"

        self.container.add_child(self.made_with_duck)

        container.add_child(self.container)
