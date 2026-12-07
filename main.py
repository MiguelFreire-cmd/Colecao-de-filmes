import flet as ft
from src.view.login import Login
from src.view.cadastro import Cadastro
from src.view.principal import Principal
from src.view.colecao_filmes import Colecao
def main(pg:ft.Page):
    def navegacao(e):
        item_clicado = e.control.selected_index

        if item_clicado ==0:
            pg.navigate("/filmes")
        if item_clicado ==1:
            pg.navigate("/login")

    tela_navegacao = ft.NavigationBar(destinations=[
                                        ft.NavigationBarDestination(icon=ft.Icons.MOVIE, label="Coleção de Filmes"),
                                        ft.NavigationBarDestination(icon=ft.Icons.EXIT_TO_APP, label="Sair"),
                                        ],
                                        on_change=navegacao, bgcolor= "#18181D", indicator_color="#C9184A", overlay_color="#410718")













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
        elif pg.route == "/filmes":
            tela_filmes = Colecao(pg)
            tela_filmes.navigation_bar = tela_navegacao
            pg.views.append(tela_filmes)



        pg.update()

    pg.on_route_change = roteament
    roteament()

    pg.navigate("/login")
ft.run(main)