import flet as ft
from src.view.login import Login
from src.view.cadastro import Cadastro
from src.view.principal import Principal
def main(pg:ft.Page):
    def navegacao(e):
        item_clicado = e.control.selected_index

        if item_clicado ==1:
            pg.navigate("/login")

    tela_navegacao = ft.NavigationBar(destinations=[
                                        ft.NavigationBarDestination(icon=ft.Icons.MOVIE, label="Coleção de Filmes"),
                                        ft.NavigationBarDestination(icon=ft.Icons.EXIT_TO_APP, label="Sair"),
                                        ],
                                        on_change=navegacao, bgcolor= "#C9184A", indicator_color="#ffffff", overlay_color="#C9184A")













    def roteament(e=None):
        pg.views.clear()

        if pg.route == "/cadastro":
            tela_cadastro = Cadastro(pg)
            pg.views.append(tela_cadastro)
        elif pg.route == "/login":
            tela_login = Login(pg)
            pg.views.append(tela_login)
        elif pg.route == "/principal":
            tela_principal = Principal(pg)
            tela_principal.navigation_bar = tela_navegacao
            pg.views.append(tela_principal)



        pg.update()

    pg.on_route_change = roteament
    roteament()

    pg.navigate("/login")
ft.run(main)