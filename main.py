import flet as ft
from router import Router
from ui.theme import apply_theme

def main(page: ft.Page):
    print("Initializing main...")
    apply_theme(page)
    
    # Configurações globais de scroll
    page.scroll = ft.ScrollMode.ADAPTIVE
    
    # Router
    router = Router(page)
    
    print("Current page route:", page.route)
    page.go(page.route if getattr(page, "route", None) else "/")

if __name__ == "__main__":
    import flet as ft # Just to be sure
    if hasattr(ft, "run"):
        ft.run(main)
    else:
        ft.app(target=main)
