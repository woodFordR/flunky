"""
Base page. Handles shared layout, theme.
"""

from duck.html.components.container import FlexContainer
from duck.html.components.page import Page

from web.ui.components.layout import global_theme_style


class BasePage(Page):
    """
    Base page for all pages.
    Handles shared layout, styling
    Subclasses override `build_page()` to add page-specific content.
    """

    def on_create(self):
        super().on_create()

        # Inject shared :root theme variables into the real page <head>
        self.add_to_head(global_theme_style())

        # Page metadata
        self.set_title("🫟 Flunky 🪏")
        self.set_description("A reactive app built with Duck")

        # Main layout container (centered, max-width 600px)
        main = FlexContainer(flex_direction="column")
        main.style.update(
            {
                "max-width": "600px",
                "margin": "0 auto",
                "padding": "20px",
                "font-family": "blinker-black",
            }
        )

        # Let subclasses add their own content
        self.build_page(main)

        # Add main container to page
        self.add_to_body(main)

    def build_page(self, container):
        """
        Override in subclasses to add page-specific content.

        Args:
            container: The main FlexContainer to add content to.
        """
        pass
