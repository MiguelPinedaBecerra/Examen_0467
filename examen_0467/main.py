import flet as ft

def main(page: ft.Page):
    page.title = "Examen 0467"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER

ft.Text(
    value="Registro de  Participantes",
    size=30,
    color=ft.Colors.BLACK,
    weight=ft.FontWeight.BOLD,
    italic=False,
    text_align=ft.TextAlign.CENTER,
    max_lines=2,
    overflow=ft.TextOverflow.ELLIPSIS
)
ft.TextField(
    label="Nombre",
    hint_text="Ingresa tu nombre",
)
ft.TextField(
    label="Correo electrónico",
    hint_text="Ingresa tu correo electrónico",
)
ft.TextField(
    label="Nombre",
    hint_text="Taller de interes",

)
taller_dropdown = ft.Dropdown(
    options=[
        ft.dropdown.Option("Python para pricipiantes"),
        ft.dropdown.Option("Flet intermedio"),
        ft.dropdown.Option("Analisis de datos con pandas"),
    ],
    label="Taller de interes"
)
grupo=ft.RadioGroup(
    content=ft.Row(
            ft.Radio(value="Opcion A", label="Pago completo"),
            ft.Radio(value="Opcion B", label="Pago a cuotas"),
    ),
    value="Modalidad de pago"
)
ft.Chechbox(
    label="Requiere computadora portátil",
    value = False
    
    )






ft.run(main)