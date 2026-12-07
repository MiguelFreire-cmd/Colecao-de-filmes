import flet as ft

from src.model.usuario import Usuario

class Login(ft.View):
    def __init__(self,pg:ft.Page):
        super().__init__()

        self.width = 800
        self.height = 600
        self.title = "Formulário"
        self.bgcolor = "#000000"
        self.horizontal_alignment = "center"
        self.vertical_alignment = "center"

        title = ft.Text(value="Bem Vindo!!",
                        color="#C9184A",
                        size=50,
                        weight=700)
        subtitle = ft.Text(value="Login AQUI!!",
                        color="#C9184A",
                        size=30,
                        weight=500)
        
        self.route = "/login"
        
        self.login = ft.TextField(label="Login",
                             width=300,
                             border_color="#C9184A",
                             color="#C9184A",
                             margin=5,
                            )
        
        self.senha = ft.TextField(label="Senha",
                             width=300,
                             border_color="#C9184A",
                             color="#C9184A",
                             margin=5,
                             password= True,
                             can_reveal_password=True
                             )
        
        cadastrar = ft.Button(content="Entrar",
                              width=300,
                              height=50,
                              color= "#C9184A",
                              on_click=self.verificar
        )
        entrar = ft.TextButton(content="Não tem uma conta? Cadastre-se aqui",
                              width=300,
                              height=50,
                              style=ft.ButtonStyle(color="#C9184A"),
                              on_click=self.voltar
        )
        coluna_acesso = ft.Column(controls=[self.login,self.senha])

        coluna_botoes = ft.Column(controls=[cadastrar,entrar])
        

        self.controls = [title,subtitle,coluna_acesso, coluna_botoes]

    async def verificar(self):
    
    
            usuario = self.login.value
            senha = self.senha.value
    
            if usuario == "" or senha == "":
                self.page.show_dialog(ft.SnackBar(content="Para de ser burro e escreve",
                                                bgcolor="#FF758F"))
                return
    
            resultado = Usuario().verificar(usuario,senha)
            if resultado :
                self.page.show_dialog(ft.SnackBar(content="Deu certo meu patrão",
                            bgcolor="#FF758F"))
                self.page.session.store.set("usuario_logado",resultado.get("id_login"))
                await self.ir_para_principal()

            else:
                self.page.show_dialog(ft.SnackBar(content="Deu merda...",
                bgcolor="#C9184A"))

            Usuario().verificar(usuario,senha)

    async def voltar(self):
            await self.page.push_route("/cadastro")

    async def ir_para_principal(self):
            await self.page.push_route("/principal")