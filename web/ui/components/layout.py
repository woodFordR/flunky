from duck.html.components.style import Style


def global_theme_style():
    return Style(
        inner_html="""
        :root {
            --bg-primary: #00af87;     /* dark_cyan */
            --text-primary: #262626;   /* grey15 */
            --accent-color: #8700af;   /* dark_magenta */
            --text-secondary: #d7d7d7;   /* grey84 */
            --secondary-accent: #5f00d7;   /* purple3 */
            --secondary-primary: #008787;   /* turquoise4 */
        }

        body {
            background-color: var(--secondary-accent);
            color: var(--text-primary);
            font-family: blinker-black;
            margin: 0;
            padding: 0;
            min-height: 100vh;
        }
    """
    )
