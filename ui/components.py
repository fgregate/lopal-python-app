import flet as ft
from .theme import *

def header_text(text: str, color=PRIMARY_COLOR):
    return ft.Text(text, size=28, weight=ft.FontWeight.BOLD, color=color, text_align=ft.TextAlign.CENTER)

def body_text(text: str, color=TEXT_PRIMARY):
    return ft.Text(text, size=16, color=color, text_align=ft.TextAlign.LEFT)

def neon_button(text: str, on_click, icon=None, color=PRIMARY_COLOR):
    return ft.ElevatedButton(
        text=text,
        icon=icon,
        on_click=on_click,
        style=ft.ButtonStyle(
            color=BG_COLOR,
            bgcolor=color,
            padding=20,
            shape=ft.RoundedRectangleBorder(radius=10),
            overlay_color=ft.Colors.with_opacity(0.1, ft.Colors.WHITE),
        ),
        width=300
    )

def outline_button(text: str, on_click, color=PRIMARY_COLOR):
    return ft.OutlinedButton(
        text=text,
        on_click=on_click,
        style=ft.ButtonStyle(
            color=color,
            side=ft.BorderSide(2, color),
            padding=20,
            shape=ft.RoundedRectangleBorder(radius=10),
        ),
        width=300
    )

def code_block(code_str: str):
    return ft.Container(
        content=ft.Text(code_str, font_family="FiraCode", size=14, color=SECONDARY_COLOR, selectable=True),
        bgcolor=SURFACE_COLOR,
        padding=15,
        border_radius=8,
        border=ft.border.all(1, ft.Colors.with_opacity(0.2, SECONDARY_COLOR)),
        margin=ft.margin.symmetric(vertical=10)
    )

def xp_bubble(xp: int):
    return ft.Container(
        content=ft.Row([
            ft.Icon("star_rounded", color=ft.Colors.AMBER, size=20),
            ft.Text(f"{xp} XP", weight=ft.FontWeight.BOLD, color=ft.Colors.AMBER)
        ], alignment=ft.MainAxisAlignment.CENTER, spacing=5),
        padding=ft.padding.symmetric(horizontal=15, vertical=5),
        border_radius=20,
        bgcolor=ft.Colors.with_opacity(0.1, ft.Colors.AMBER)
    )

def module_card(module, completed: bool, on_click):
    status_icon = "check_circle_rounded" if completed else "play_arrow_rounded"
    status_color = SUCCESS_COLOR if completed else PRIMARY_COLOR
    
    return ft.GestureDetector(
        on_tap=on_click,
        content=ft.Container(
            content=ft.Row([
                ft.Container(
                    content=ft.Icon(status_icon, color=BG_COLOR, size=30),
                    bgcolor=status_color,
                    padding=10,
                    border_radius=15,
                    shape=ft.BoxShape.CIRCLE
                ),
                ft.Column([
                    ft.Text(module["title"], size=18, weight=ft.FontWeight.BOLD, color=TEXT_PRIMARY),
                    ft.Text(module["description"][:50] + "...", size=14, color=TEXT_SECONDARY),
                ], expand=True),
                ft.Icon("arrow_forward_ios_rounded", color=TEXT_SECONDARY, size=15)
            ]),
            padding=20,
            border_radius=15,
            bgcolor=SURFACE_COLOR,
            border=ft.border.all(2, status_color) if not completed else None,
            shadow=ft.BoxShadow(spread_radius=1, blur_radius=10, color=ft.Colors.with_opacity(0.2, status_color)) if not completed else None
        )
    )
