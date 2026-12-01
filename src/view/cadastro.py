import flet as ft 
from src.model.usuario import Usuario
from src.view.login import Login

class Cadastro(ft.View):

    def __init__(self,pg:ft.Page):
        super().__init__()

        self.width = 800
        self.height = 600
        self.title = "Formulário"
        self.bgcolor = "#0D0D0F"
        self.horizontal_alignment = "center"
        self.vertical_alignment = "center"

        self.route = "/cadastro"

        title = ft.Text(value="Criar Nova Conta",
                        color="#C9184A",
                        weight=700,
                        size=30)
        subtitle = ft.Text(value="Preencha os dados abaixo",
                        color="#C9184A",
                        weight=500,
                        size=20)
        
        self.login = ft.TextField(label="Login",
                             width=300,
                             color= "#F4F4F6",
                             bgcolor="#24242C",
                             border_color="#C9184A",
                             focused_border_color="#C9184A",
                             label_style=ft.TextStyle(color="#C9184A"),
                             margin=5)
        
        self.senha = ft.TextField(label="Senha",
                             width=300,
                             color= "#F4F4F6",
                             bgcolor="#24242C",
                             border_color="#C9184A",
                             focused_border_color="#C9184A",
                             label_style=ft.TextStyle(color="#C9184A"),
                             margin=5,
                             password= True,
                             can_reveal_password=True
                             )
        
        cadastrar = ft.Button(content="Cadastrar",
                              width=300,
                              height=50,
                              on_click=self.cadastrar,
                              color="#C9184A",
                              style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=5))
        )
        entrar = ft.TextButton(content="Já tem uma conta? Clique para entrar",
                              width=300,
                              height=50,
                              style=ft.ButtonStyle(color="#C9184A"),
                              on_click=self.ir
        )
        coluna_acesso = ft.Column(controls=[self.login,self.senha])

        coluna_botoes = ft.Column(controls=[cadastrar,entrar])
        

        self.controls = [title,subtitle,coluna_acesso, coluna_botoes]

    def cadastrar(self):


        usuario = self.login.value
        senha = self.senha.value

        if usuario == "" or senha == "":
            self.page.show_dialog(ft.SnackBar(content="Para de ser burro e escreve",
                                            bgcolor="#18181D",))
            return

        resultado = Usuario().cadastrar(usuario,senha)
        if resultado == True:
            self.page.show_dialog(ft.SnackBar(content="Deu certo meu patrão",
                        bgcolor="#18181D"))
        else:
            self.page.show_dialog(ft.SnackBar(content="Deu merda...",
            bgcolor="#C9184A"))

    async def ir(self):
        await self.page.push_route("/login")