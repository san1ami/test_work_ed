from db import main_db
import flet as ft


def main(page: ft.Page):
    page.title = 'Product List'
    page.theme_mode = ft.ThemeMode.LIGHT

    product_list = ft.Column(spacing=10)
    filter_type = 'all'

    def load_product():
        product_list.controls.clear()
        for product_id, product_text, completed in main_db.get_products(filter_type):
            product_list.controls.append(
                create_product_row(product_id=product_id, product_text=product_text, completed=completed)
            )
        page.update()

    def create_product_row(product_id, product_text, completed):
        product_field = ft.TextField(value=product_text, read_only=True, expand=True)

        checkbox_product = ft.Checkbox(
            value=bool(completed),
            on_change=lambda e: toggle_product(product_id, e.control.value)
        )

        return ft.Row([checkbox_product, product_field])

    def toggle_product(product_id, is_completed):
        main_db.update_product(product_id=product_id, completed=int(is_completed))
        load_product()

    def add_product(_):
        if product_input.value:
            product = product_input.value
            product_id = main_db.add_product(product)

            product_input.value = ""
            load_product()
            page.update()

    def set_filter(filter_value):
        nonlocal filter_type
        filter_type = filter_value
        load_product()

    filter_buttons = ft.Row([
        ft.ElevatedButton('Все', on_click=lambda e: set_filter('all'), icon=ft.Icons.ALL_INBOX),
        ft.ElevatedButton('Невыполненные', on_click=lambda e: set_filter('uncompleted'), icon=ft.Icons.STOP_OUTLINED),
        ft.ElevatedButton('Выполненные', on_click=lambda e: set_filter('completed'), icon=ft.Icons.CHECK_BOX)
    ], alignment=ft.MainAxisAlignment.SPACE_EVENLY)

    product_input = ft.TextField(label="Введите продукт", expand=True, on_submit=add_product)
    add_button = ft.IconButton(icon=ft.Icons.SEND, on_click=add_product)

    page.add(
        ft.Row([product_input, add_button]),
        filter_buttons,
        product_list
    )
    load_product()


if __name__ == "__main__":
    main_db.init_db()
    ft.app(target=main)
