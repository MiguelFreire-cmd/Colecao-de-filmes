import flet as ft

from src.model.usuario import Usuario

class Principal(ft.View):
    def __init__(self,pg:ft.Page):
        super().__init__()

        self.width = 800
        self.height = 600
        self.title = "Formulário"
        self.bgcolor = "#0D0D0F"
        self.vertical_alignment = "center"
        self.horizontal_alignment = "center"

        dados_usuario = pg.session.store.get("usuario_logado")

        logo = ft.Image(src="assets/logo.png",
                        width=700,
                        height=400)

        subtitle = ft.Text(value=f"{dados_usuario} Manda tudo para eu roubar suas informações",
                        color="#FF758F",
                        size=20,)


        self.route = "/principal"

        self.controls = [logo,subtitle]