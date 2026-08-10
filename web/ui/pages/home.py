from duck.html.components import to_component
from duck.html.components.button import Button
from duck.html.components.container import FlexContainer
from duck.html.components.label import Label
from duck.html.components.page import Page


class HomePage(Page):
    def on_create(self):
        super().on_create()
        self.set_author("AK")
        self.set_title("Home - Flunky")
        self.set_description("Flunky Welcome, a premier platform.")
        self.set_favicon("/static/images/favicon.ico")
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
        self.style["font-family"] = "blinker-regular"
        self.set_title("Flunky")

        # Initialize counter
        self.counter = 0

        def on_btn_click(btn, *_):
            self.counter += 1
            self.label.text = self.counter

        # Container for components alignment
        self.container = FlexContainer()
        self.container.style.update(
            {
                "gap": "50px",
                "flex-direction": "column",
                "align-items": "center",
                "justify-content": "center",
                "padding": "20px",
            }
        )

        # Add heading
        self.heading = to_component("Flunky", "h1", color="#5a9")
        self.container.add_child(self.heading)

        # Add label showing live counter
        self.label = Label(text=self.counter)
        self.label.color = "darkgreen"
        self.label.style["font-size"] = "1.5rem"
        self.container.add_child(self.label)

        # Initialize button
        self.btn = Button(text="Increment")
        self.btn.color = "white"
        self.btn.bg_color = "purple"
        self.btn.style.update({"padding": "20px", "font-size": "1.2rem"})

        # Bind button to increment counter
        self.btn.bind(
            "click",
            on_btn_click,
            update_targets=[self.label],
            update_self=False,
        )

        # Add button to container and container to page
        self.container.add_child(self.btn)
        self.add_to_body(self.container)
