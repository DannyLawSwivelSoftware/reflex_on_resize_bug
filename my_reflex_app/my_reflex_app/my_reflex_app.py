import reflex as rx

app = rx.App()


def initAllPages():
    try:
        from .page1 import page1

        app.add_page(page1, route="/page1")

        from .page2 import page2

        app.add_page(page2, route="/page2")
    except Exception as e:
        print(e)


initAllPages()
