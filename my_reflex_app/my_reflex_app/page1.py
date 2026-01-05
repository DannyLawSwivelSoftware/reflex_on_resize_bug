"""Welcome to Reflex! This file outlines the steps to create a basic app."""

import reflex as rx

from rxconfig import config


class State(rx.State):
    """The app state."""

    async def handle_resize(self, width: int, height: int):

        return State.get_container_size()

    def get_container_size(self):

        print("\u200b🎯 get_container_size() was called!")
        return rx.call_script(
            """
            (async () => {
                await new Promise(resolve => setTimeout(resolve, 100));
                const container = document.getElementById('pdf-viewer-container');
                if (container) {
                    const rect = container.getBoundingClientRect();
                    console.log("Container dimensions:", rect.width, "x", rect.height);
                    return {
                        "width": Math.floor(rect.width),
                        "height": Math.floor(rect.height)
                    };
                }
                return {"width": 800, "height": 600};
            })()
            """,
            callback=State.get_data_from_javascript,
        )

    def get_data_from_javascript(self, size: dict[str, int]):
        print(f"🎯 get_data_from_javascript() ！size: {size}")


def page1() -> rx.Component:
    # Welcome Page (Index)
    return rx.container(
        rx.color_mode.button(position="top-right"),
        rx.vstack(
            rx.heading("Welcome to Reflex! page1", size="9"),
            rx.link(
                rx.button("Check out our docs!"),
                href="https://reflex.dev/docs/getting-started/introduction/",
                is_external=True,
            ),
            rx.vstack(
                rx.box("Resize the window to see on_resize in action!", size="4"),
                width="1111x",
                height="1111px",
                id="pdf-viewer-container",
            ),
            spacing="5",
            justify="center",
            min_height="85vh",
        ),
        rx.window_event_listener(on_resize=State.handle_resize.debounce(200)),
    )


app = rx.App()
app.add_page(page1, route="/page1")
