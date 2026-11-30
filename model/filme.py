from src.database.conexao import Conexao

class Filme:
    def __init__(self):
        pass

    @staticmethod
    def adicionar(id_login:str, id_filme:int, filme:str,genero:str, realizador:str, streaming:str, data_de_lançamento:int) -> int:
            conexao, cursor = Conexao().conectar()
            
            if conexao == None:
                print("Erro ao tentar conectar na tb_despesas!")
                return None
    
            try:
                cursor.execute("""
                            INSERT INTO tb_filmes(id_filme, id_login, filme, genero, realizador, streaming, data_de_lançamento)
                            VALUES (%s, %s,%s, %s, %s, %s);
                            """,
                            [id_filme,id_login, filme, genero, realizador, streaming, data_de_lançamento])
                id_filme=cursor.lastrowid
                conexao.commit()
                conexao.close()
    
                return id_filme
            except Exception as erro:
                print(f"ERRO AO ADICIONAR: {erro}")
                return None


    @staticmethod
    def excluir(id_filme:int) -> bool:
        conexao, cursor = Conexao().conectar()
        if not conexao:
            print("Erro ao conectar")

        try:  
            cursor.execute("""
                            DELETE FROM tb_filmes
                            WHERE id_filme = %s;                    
                            """,
                            [id_filme])
            conexao.commit()
            conexao.close()
            return True
        except Exception as erro:
            print(f"Erro ao excluir: {erro}")
            return False
