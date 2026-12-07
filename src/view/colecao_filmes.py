import flet as ft
import pandas as pd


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
        self.lista_filmes = []
        title = ft.Text(value="Despesas por categoria",
                        color="#C9184A",
                        size=30,)
        self.route = "/filmes"

        self.filme = ft.TextField(label="Filme",
                             color= "#F4F4F6",
                             bgcolor="#24242C",
                             border_color="#C9184A",
                             focused_border_color="#C9184A",
                             label_style=ft.TextStyle(color="#C9184A"),
                             )
        self.realizador = ft.TextField(label="Diretor",
                             color= "#F4F4F6",
                             bgcolor="#24242C",
                             border_color="#C9184A",
                             focused_border_color="#C9184A",
                             label_style=ft.TextStyle(color="#C9184A"),
                             )
        self.data = ft.DatePicker()

        self.campo_data = ft.Button(icon=ft.Icons.CALENDAR_MONTH,on_click=lambda _: self.page.show_dialog(self.data),bgcolor="#24242C",color= "#F4F4F6",height=50, style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=5)) )
        
        self.genero = ft.TextField(label="gênero",
                             color= "#F4F4F6",
                             bgcolor="#24242C",
                             border_color="#C9184A",
                             focused_border_color="#C9184A",
                             label_style=ft.TextStyle(color="#C9184A"),
                             )
        self.onde = ft.Dropdown(
            label="Onde Assistir",
            options=[
                ft.DropdownOption("Netflix"),
                ft.DropdownOption("Prime Video"),
                ft.DropdownOption("Disney"),
                ft.DropdownOption("HBO MAX"),
            ],              color= "#F4F4F6",
                            bgcolor="#666669",
                            border_color="#C9184A",
                            focused_border_color="#C9184A",
                            label_style=ft.TextStyle(color="#C9184A"),)
        
        self.seletor = ft.FilePicker()

        self.botao_csv = ft.Button(
            icon=ft.Icon(ft.Icons.UPLOAD_FILE),
            bgcolor="#C9184A",
            color="#F4F4F6",
            height=40,
            style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=5)),
            on_click=self.abrir
            
            
            
        )

        self.butão_adicionar = ft.Button(content="Salvar Filme",
                                    bgcolor="#F4F4F6",
                                    color= "#C9184A",
                                    width=200,
                                    height=40,
                                    style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=5)),
                                    on_click=self.cadastrar_filme)

        self.butão_lista = ft.Button(content="Visualizar Filme",
                                    bgcolor="#F4F4F6",
                                    color= "#C9184A",
                                    width=200,
                                    height=40,
                                    style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=5)),
                                    on_click=self.recuperar_despesas)

        linha_informações = ft.Row(controls=[self.filme, self.genero, self.realizador,self.onde,self.campo_data,],
                                   alignment=ft.MainAxisAlignment.CENTER,)
        linha_botões = ft.Row(controls=[self.butão_adicionar,self.butão_lista,self.botao_csv],
                                   alignment=ft.MainAxisAlignment.CENTER,)

        coluna_items = ft.Column(controls=[linha_informações,linha_botões],
                                 alignment=ft.MainAxisAlignment.CENTER,
                                 horizontal_alignment=ft.CrossAxisAlignment.CENTER,)

        container_valores = ft.Container(content=coluna_items,
                                        alignment=ft.Alignment.CENTER,
                                        bgcolor="#18181D",
                                        padding=20,
                                        border_radius=10,)
        
        tabela_filmes = ft.DataTable(columns=[ft.DataColumn(label="ID FILME"),
                                                ft.DataColumn(label="ID LOGIN"),
                                                ft.DataColumn(label="FILME"),
                                                ft.DataColumn(label="GÊNERO"),
                                                ft.DataColumn(label="DIRETOR"),
                                                ft.DataColumn(label="STREAMING"),
                                                ft.DataColumn(label="DATA"),
                                                ft.DataColumn(label="EXCLUIR FILME")],
                                                rows=self.lista_filmes, heading_row_color="#C9184A",)


        self.controls = [title, container_valores, tabela_filmes]


    async def abrir(self, e):


        arquivos = await self.seletor.pick_files(
                                        allow_multiple=False,
                                        allowed_extensions=["csv"])

        if arquivos:
            caminho = arquivos[0].path
            filmes = pd.read_csv(caminho, sep=";")


            for _,csv in filmes.iterrows():
                        filme = csv["filme"]
                        genero = csv["genero"]
                        diretor = csv["realizador"]
                        streaming = csv["streaming"]
                        data = datetime.strptime(
                                csv["data_de_lançamento"],
                                "%d/%m/%Y"
                            ).strftime("%Y-%m-%d")

                        Filme().adicionar(
                            self.dados_usuario,
                            filme,
                            genero,
                            diretor,
                            streaming,
                            data,
                        )

            self.recuperar_despesas()
            self.page.update()

    def cadastrar_filme(self):
        filme = self.filme.value
        autor = self.realizador.value
        data = self.data.value
        genero = self.genero.value
        streaming = self.onde.value

        Filme().adicionar(self.dados_usuario,filme, genero,  autor, streaming, data  )
        

    def recuperar_despesas(self):
        self.lista_filmes.clear()
        colecao = Filme().pegar(self.dados_usuario)


        for x in colecao:
            id_filme = x.get("id_filme")
            filme = x.get("filme")
            genero = x.get("genero")
            auto = x.get("realizador")
            streaming = x.get("streaming")
            data = x.get("data_de_lançamento")
            id_login = x.get("id_login")

            dados_linha = ft.DataRow(cells=[ft.DataCell(content=f"{id_filme}"),
                                            ft.DataCell(content=f"{id_login}"),
                                            ft.DataCell(content=f"{filme}"),
                                            ft.DataCell(content=f"{genero}"),
                                            ft.DataCell(content=f"{auto}"),
                                            ft.DataCell(content=f"{streaming}"),
                                            ft.DataCell(content=f"{data}"),
                                            ft.DataCell(ft.Button(icon=ft.Icon(ft.Icons.DELETE_FOREVER),
                                                        bgcolor="#C9184A",
                                                        color="#F4F4F6",
                                                        key=x.get("id_filme"),
                                                        on_click=self.excluir_lista,
                                                        width=125,
                                                        style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=5)),))], color="#ffffff")

            self.lista_filmes.append(dados_linha)
        self.page.update()   

    def excluir_lista(self,botao_excluir):

        id_filme = botao_excluir.control.key
        Filme().excluir(id_filme)

        self.recuperar_despesas()



    def csv(self, e: ft.FilePickerResultEvent):
        if e.files:
            caminho_csv = e.files[0].path
            filmes = pd.read_csv(caminho_csv)

            for csv in filmes.iterrows():
                filme = csv.get["filme"]
                genero = csv.get["genero"]
                diretor = csv.get["realizador"]
                streaming = csv.get["streaming"]
                data = csv.get ["data_de_lançamento"]
                Filme().adicionar(
                    filme,
                    genero,
                    diretor,
                    streaming,
                    data,
                    self.dados_usuario
                )

            self.recuperar_despesas()
            self.page.update()