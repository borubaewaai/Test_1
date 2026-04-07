import flet as ft

def main(page: ft.Page):
    page.title = "Тест 1"
    page.theme_mode = ft.ThemeMode.LIGHT

    history = []
    favorites = []
    last_name = ""

    name_input = ft.TextField(label="Введите имя")
    greeting_text = ft.Text("")

    history_text = ft.Text("История пуста")
    favorites_text = ft.Text("Избранных имен пока нет")

    def hello(e):
        nonlocal last_name, history

        name = name_input.value.strip()

        if name == "":
            greeting_text.value = "Введите имя"
            page.update()
            return

        text = f"Привет, {name}!"
        greeting_text.value = text

        history.append(text)

        if len(history) > 5:
            history = history[-5:]

        history_text.value = "\n".join(history)

        last_name = name
        name_input.value = ""
        page.update()

    def add_favorite(e):
        nonlocal last_name

        if last_name == "":
            favorites_text.value = "Сначала добавьте приветствие"
            page.update()
            return

        if last_name not in favorites:
            favorites.append(last_name)

        favorites_text.value = "\n".join(favorites)
        page.update()

    page.add(
        ft.Text("Генератор приветствий", size=25),
        name_input,
        ft.ElevatedButton("Поздороваться", on_click=hello),
        ft.ElevatedButton("Добавить в избранное", on_click=add_favorite),
        ft.Text("Приветствие:"),
        greeting_text,
        ft.Text("История (последние 5):"),
        history_text,
        ft.Text("Любимые имена:"),
        favorites_text
    )

ft.app(target=main)