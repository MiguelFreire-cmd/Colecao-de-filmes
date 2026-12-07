from src.database.conexao import Conexao

class Filme:
    def __init__(self):
        pass

    @staticmethod
    def adicionar(id_login:str, filme:str,genero:str, realizador:str, streaming:str, data_de_lançamento:int) -> int:
            conexao, cursor = Conexao().conectar()
            
            if conexao == None:
                print("Erro ao tentar conectar na tb_filmes!")
                return None
    
            try:
                cursor.execute("""
                            INSERT INTO tb_filmes(filme, genero, realizador, streaming, data_de_lançamento, id_login )
                            VALUES (%s, %s,%s, %s, %s, %s);
                            """,
                            [filme, genero, realizador, streaming, data_de_lançamento,id_login])
                id_filme = cursor.lastrowid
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

    @staticmethod
    def pegar(id_login: str) -> list:
        conexao, cursor = Conexao().conectar()
        if not conexao:
            print("Erro ao conectar")
            return []  # Retorna lista vazia em vez de None

        try:
            cursor.execute("""
                SELECT
                    id_filme,
                    filme,
                    genero,
                    realizador,
                    streaming,
                    data_de_lançamento,
                    id_login
                FROM tb_filmes
                WHERE id_login = %s;
            """, [id_login])
            
            pegador = cursor.fetchall()
            conexao.close()
            return pegador
        except Exception as erro:
            print(f"Erro ao recuperar dados: {erro}")
            return []  # Retorna lista vazia em vez de None