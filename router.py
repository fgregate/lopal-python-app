import flet as ft
from views.home import HomeView
from views.theory import TheoryView
from views.quiz import QuizView

class Router:
    def __init__(self, page: ft.Page):
        self.page = page
        self.page.on_route_change = self.route_change
        self.page.on_view_pop = self.view_pop
        
        # O histórico das rotas
        self.routes = {
            "/": HomeView,
            "/theory": TheoryView,
            "/quiz": QuizView
        }

    def route_change(self, route):
        print("route_change triggered with:", route, "page.route:", self.page.route)
        self.page.views.clear()
        
        route_str = getattr(self.page, "route", "/")
        if not route_str:
            route_str = "/"
            
        troute = ft.TemplateRoute(route_str)
        
        if troute.match("/"):
            self.page.views.append(self.routes["/"](self.page))
        elif troute.match("/theory/:id"):
            self.page.views.append(self.routes["/theory"](self.page, troute.id))
        elif troute.match("/quiz/:id"):
            self.page.views.append(self.routes["/quiz"](self.page, troute.id))
        else:
            self.page.views.append(self.routes["/"](self.page))
            
        self.page.update()
        print("Views after route:", len(self.page.views))

    def view_pop(self, view):
        self.page.views.pop()
        top_view = self.page.views[-1]
        self.page.go(top_view.route)
