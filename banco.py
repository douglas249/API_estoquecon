import psycopg

def conectar():
    conexao = psycopg.connect(  
        host = "127.0.0.1",
        database = "estoqueCON",
        user = "root",
        password = "douglas@@123"

    )
    return conexao