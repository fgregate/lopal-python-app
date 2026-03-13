import flet as ft
from ui.theme import *
from ui.components import *
from content.lopal_data import MODULES
from database.db import add_xp, complete_module
import time

def QuizView(page: ft.Page, module_id: str):
    module = next((m for m in MODULES if m["id"] == module_id), None)
    
    if not module:
        return ft.View(route=f"/quiz/{module_id}", controls=[ft.Text("Módulo não encontrado")])
        
    exercises = module["exercises"]
    exercise = exercises[0] # Single exercise for vertical slice
    
    selected_option = [None]
    feedback_text = ft.Text("", size=16, text_align=ft.TextAlign.CENTER)
    
    options_col = ft.Column(spacing=10, horizontal_alignment=ft.CrossAxisAlignment.STRETCH)
    
    def on_submit(e):
        if selected_option[0] is None:
            feedback_text.value = "Selecione uma opção antes de verificar!"
            feedback_text.color = ft.Colors.AMBER
            page.update()
            return
            
        if selected_option[0] == exercise["answer"]:
            # Correct
            feedback_text.value = f"Correto! +50 XP\n{exercise.get('explanation', '')}"
            feedback_text.color = SUCCESS_COLOR
            # Save progress
            add_xp(50)
            complete_module(module_id)
            
            # Change UI
            submit_btn.text = "Continuar Módulo"
            submit_btn.icon = "check_circle_rounded"
            submit_btn.on_click = lambda _: page.go("/")
            submit_btn.style.bgcolor = SUCCESS_COLOR
        else:
            feedback_text.value = "Incorreto. Leia a teoria e tente novamente!"
            feedback_text.color = ERROR_COLOR
            
        page.update()
    
    def select_option(index, control):
        selected_option[0] = index
        for i, c in enumerate(options_col.controls):
            if i == index:
                c.style.side = ft.BorderSide(2, PRIMARY_COLOR)
                c.style.bgcolor = ft.Colors.with_opacity(0.1, PRIMARY_COLOR)
                c.content.color = PRIMARY_COLOR # Apply color to the Text control inside the button
            else:
                c.style.side = ft.BorderSide(1, ft.Colors.with_opacity(0.2, TEXT_PRIMARY))
                c.style.bgcolor = ft.Colors.TRANSPARENT
                c.content.color = TEXT_PRIMARY # Reset color for unselected options
        page.update()

    for i, opt in enumerate(exercise["options"]):
        btn = ft.OutlinedButton(
            content=ft.Text(opt, color=TEXT_PRIMARY, size=16),
            style=ft.ButtonStyle(
                padding=20,
                shape=ft.RoundedRectangleBorder(radius=10),
                side=ft.BorderSide(1, ft.Colors.with_opacity(0.2, TEXT_PRIMARY)),
            ),
            on_click=lambda e, idx=i: select_option(idx, e.control)
        )
        options_col.controls.append(btn)
        
    submit_btn = neon_button("Verificar", on_click=on_submit)

    return ft.View(
        route=f"/quiz/{module_id}",
        controls=[
            ft.SafeArea(
                content=ft.Column([
                    ft.Row([
                        ft.IconButton("close_rounded", icon_color=TEXT_PRIMARY, on_click=lambda _: page.go("/")),
                        ft.ProgressBar(value=0.5, color=PRIMARY_COLOR, bgcolor=SURFACE_COLOR, expand=True)
                    ]),
                    ft.Container(height=10),
                    header_text("Exercício", color=SECONDARY_COLOR),
                    body_text(exercise["question"]),
                    ft.Container(height=20),
                    options_col,
                    ft.Container(expand=True),
                    feedback_text,
                    ft.Container(content=submit_btn, alignment=ft.alignment.center)
                ], expand=True, spacing=10),
                expand=True
            )
        ],
        bgcolor=BG_COLOR,
        padding=20
    )
