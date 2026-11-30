import flet as ft

from src.model.usuario import Usuario
from src.model.filme import Filme
from datetime import datetime

class Colecao(ft.View):
    def __init__(self,pg:ft.Page):
        super().__init__()

        self.width = 800
        self.height = 600
        self.title = "Formulário"
        self.bgcolor = "#0D0D0F"
        self.horizontal_alignment = "center"
        self.dados_usuario = pg.session.store.get("usuario_logado")
        self.lista_despesas = []
        title = ft.Text(value="Despesas por categoria",
                        color="#C9184A",
                        size=30,)
        self.route = "/filmes"

        self.filme = ft.TextField(label="Filme",
                             color= "#F4F4F6",
                             bgcolor="#24242C",
                             border_color="#2E2E38",
                             focused_border_color="#C9184A",
                             )
        self.realizador = ft.TextField(label="Diretor",
                             color= "#F4F4F6",
                             bgcolor="#24242C",
                             border_color="#2E2E38",
                             focused_border_color="#C9184A",
                             )
        self.data = ft.DatePicker()

        self.campo_data = ft.Button(icon=ft.Icons.CALENDAR_MONTH,on_click=lambda _: self.page.show_dialog(self.data),bgcolor="#24242C",color= "#F4F4F6",height=50, style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=5)) )
        
        self.campo_hora = ft.TextField(label="Hora ",
                                 width=300,
                                 color="#505ab4",
                                 border_color="#505ab4",
                                 bgcolor="#ffffff",
                                 
                                 )
        self.genero = ft.TextField(label="gênero",
                             color= "#F4F4F6",
                             bgcolor="#24242C",
                             border_color="#2E2E38",
                             focused_border_color="#C9184A",
                             )
        self.onde = ft.Dropdown(
            label="Onde Assistir",
            options=[
                ft.DropdownOption("Netflix"),
                ft.DropdownOption("Prime Video"),
                ft.DropdownOption("Disney"),
                ft.DropdownOption("HBO MAX"),
            ],              color= "#F4F4F6",
                            bgcolor="#24242C",
                            border_color="#2E2E38",
                            focused_border_color="#C9184A",)

        butão_adicionar = ft.Button(content="Salvar Filme",
                                    bgcolor="#F4F4F6",
                                    color= "#C9184A",
                                    width=200,
                                    height=40,
                                    style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=5)),
                                    on_click=self.cadastrar_despesas)

        linha_informações = ft.Row(controls=[self.filme, self.realizador, self.campo_data,self.genero,self.onde],
                                   alignment=ft.MainAxisAlignment.CENTER,)

        coluna_items = ft.Column(controls=[linha_informações,butão_adicionar],
                                 alignment=ft.MainAxisAlignment.CENTER,
                                 horizontal_alignment=ft.CrossAxisAlignment.CENTER,)

        container_valores = ft.Container(content=coluna_items,
                                        alignment=ft.Alignment.CENTER,
                                        bgcolor="#18181D",
                                        padding=20,
                                        border_radius=10,)
        
        tabela_despesas = ft.DataTable(columns=[ft.DataColumn(label="ID DA DESPESA"),
                                                ft.DataColumn(label="CATEGORIA"),
                                                ft.DataColumn(label="DATA"),
                                                ft.DataColumn(label="HORA"),
                                                ft.DataColumn(label="DESCRIÇÃO"),
                                                ft.DataColumn(label="VALOR"),
                                                ft.DataColumn(label="EXCLUIR DESPESA")],
                                                rows=self.lista_despesas, heading_row_color="#C9184A",)

        self.controls = [title, container_valores, tabela_despesas]

    def cadastrar_despesas(self):
        filme = self.filme.value
        autor = self.realizador.value
        data = self.data.value
        gênero = self.self.genero.value
        streaming = self.onde.value

        Filme().adicionar(self.dados_usuario, filme, autor, data, gênero, streaming)
        
