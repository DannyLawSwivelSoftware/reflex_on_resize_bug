"""Welcome to Reflex! This file outlines the steps to create a basic app."""

import reflex as rx

from rxconfig import config


class State(rx.State):
    """The app state."""

    async def handle_resize2(self, width: int, height: int):

        return State.get_container_size2()

    def get_container_size2(self):

        print("\u200b🎯 get_container_size2() was called!")
        return rx.call_script(
            """
            (async () => {
                await new Promise(resolve => setTimeout(resolve, 100));
                const container2 = document.getElementById('pdf-viewer-container2');
                if (container2) {
                    const rect = container2.getBoundingClientRect();
                    console.log("Container2 dimensions:", rect.width, "x", rect.height);
                    return {
                        "width": Math.floor(rect.width),
                        "height": Math.floor(rect.height)
                    };
                }
                return {"width": 800, "height": 600};
            })()
            """,
            callback=State.get_data_from_javascript2,
        )

    def get_data_from_javascript2(self, size: dict[str, int]):
        print(f"🎯 get_data_from_javascript2() ！size: {size}")


def page2() -> rx.Component:
    # Welcome Page (Index)
    return rx.container(
        rx.color_mode.button(position="top-right"),
        rx.vstack(
            rx.heading("Welcome to Reflex! page2", size="9"),
            rx.text(
                "Get started by editing ",
                rx.code(f"{config.app_name}/{config.app_name}.py"),
                size="5",
            ),
            rx.link(
                rx.button("Check out our docs!"),
                href="https://reflex.dev/docs/getting-started/introduction/",
                is_external=True,
            ),
            rx.vstack(
                rx.box("Resize the window to see on_resize in action!", size="4"),
                width="2222px",
                height="2222px",
                id="pdf-viewer-container2",
            ),
            spacing="5",
            justify="center",
            min_height="85vh",
        ),
        rx.window_event_listener(on_resize=State.handle_resize2.debounce(200)),
    )


app = rx.App()
app.add_page(page2, route="/page2")
