import flet as ft

# Paleta Dark Tech
BG_COLOR = "#0B0E14"
SURFACE_COLOR = "#151B26"
PRIMARY_COLOR = "#00E5FF" # Neon Cyan
SECONDARY_COLOR = "#B300FF" # Neon Purple
SUCCESS_COLOR = "#00FF66" # Neon Green
ERROR_COLOR = "#FF0055" # Neon Red
TEXT_PRIMARY = "#FFFFFF"
TEXT_SECONDARY = "#8A94A6"

def apply_theme(page: ft.Page):
    page.bgcolor = BG_COLOR
    page.theme_mode = ft.ThemeMode.DARK
    page.fonts = {
        "Inter": "https://raw.githubusercontent.com/rsms/inter/master/docs/font-files/Inter-Regular.woff2",
        "FiraCode": "https://raw.githubusercontent.com/tonsky/FiraCode/master/distr/woff2/FiraCode-Regular.woff2"
    }
    
    page.theme = ft.Theme(
        font_family="Inter",
        color_scheme=ft.ColorScheme(
            surface=SURFACE_COLOR,
            primary=PRIMARY_COLOR,
            secondary=SECONDARY_COLOR,
            error=ERROR_COLOR,
            on_surface=TEXT_PRIMARY,
        )
    )
