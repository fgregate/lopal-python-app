import flet as ft
from ui.theme import *
from ui.components import *
from content.lopal_data import MODULES
from database.db import get_user_xp, get_module_completion

def HomeView(page: ft.Page):
    xp = get_user_xp()
    
    modules_list = []
    for mod in MODULES:
        completed = get_module_completion(mod["id"])
        card = module_card(
            module=mod,
            completed=completed,
            on_click=lambda e, m_id=mod["id"]: page.go(f"/theory/{m_id}")
        )
        modules_list.append(card)

    return ft.View(
        route="/",
        controls=[
            ft.SafeArea(
                content=ft.Column([
                    ft.Row([
                        header_text("LOPAL"),
                        xp_bubble(xp)
                    ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                    ft.Divider(color=ft.Colors.with_opacity(0.1, TEXT_PRIMARY)),
                    body_text("Sua trilha de aprendizagem", color=TEXT_SECONDARY),
                    ft.Container(height=10),
                    *modules_list
                ], spacing=15, scroll=ft.ScrollMode.ADAPTIVE),
                expand=True
            )
        ],
        bgcolor=BG_COLOR,
        padding=20
    )
