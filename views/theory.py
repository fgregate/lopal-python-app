import flet as ft
from ui.theme import *
from ui.components import *
from content.lopal_data import MODULES

def TheoryView(page: ft.Page, module_id: str):
    module = next((m for m in MODULES if m["id"] == module_id), None)
    
    if not module:
        return ft.View(route=f"/theory/{module_id}", controls=[ft.Text("Módulo não encontrado")])
    
    content_controls = []
    
    parts = module["theory"].split("Exemplo:\n")
    content_controls.append(body_text(parts[0]))
    
    if len(parts) > 1:
        content_controls.append(ft.Text("Exemplo Prático:", weight=ft.FontWeight.BOLD, color=PRIMARY_COLOR, size=18))
        content_controls.append(code_block(parts[1]))

    return ft.View(
        route=f"/theory/{module_id}",
        controls=[
            ft.SafeArea(
                content=ft.Column([
                    ft.Row([
                        ft.IconButton("arrow_back_ios_rounded", icon_color=TEXT_PRIMARY, on_click=lambda _: page.go("/")),
                        header_text("Apostila", color=PRIMARY_COLOR)
                    ]),
                    ft.Text(module["title"], size=22, weight=ft.FontWeight.W_800, color=TEXT_PRIMARY),
                    ft.Divider(color=ft.Colors.with_opacity(0.1, TEXT_PRIMARY)),
                    *content_controls,
                    ft.Container(expand=True),
                    neon_button("Ir para o Exercício", on_click=lambda e: page.go(f"/quiz/{module_id}"), icon="play_arrow_rounded")
                ], spacing=15, expand=True),
                expand=True
            )
        ],
        bgcolor=BG_COLOR,
        padding=20
    )
