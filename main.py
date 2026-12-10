import fastapi

from fastapi import HTTPException

from banco import conectar

from pydantic import BaseModel



class Pedidos(BaseModel):

    nome_do_material: str
    tipo_do_material: str    
    quantidade_do_material: int


app = fastapi.FastAPI()



@app.post("/tabela_de_pedidos/")
def cadastrar_tabela():

    conexao = conectar()

    cursor = conexao.cursor()

    cursor.execute("""  


                    CREATE TABLE IF NOT EXISTS pedido (
                    
                    id INT PRIMARY KEY AUTO_INCREMENT,
                    nome VARCHAR(100) NOT NULL,
                    tipo VARCHAR (100) NOT NULL,
                    quantidade INT NOT NULL
                    
                    );
""")




@app.post("/pedidos/")

def cadastrar_pedido(
    
    pedido: Pedidos
    
    ):

    conexao = conectar()

    cursor = conexao.cursor()

    cursor.execute ("""         

                    INSERT INTO pedido (nome,tipo, quantidade)
                    VALUES (%s,%s,%s);""", 

                    (   
                            pedido.nome_do_material,
                            pedido.tipo_do_material,
                            pedido.quantidade_do_material

                    ))
    
    conexao.commit()
    cursor.close()
    conexao.close()


@app.get("/pedidos/")
def pedido():
    pass




class Estoque(BaseModel):

    nome: str
    tipo: str
    quantidade: int
    preco: float
    descricao: str


@app.post("/tabela_de_estoque/")
def criar_tabela_estoque():

    conexao = conectar()

    cursor = conexao.cursor()

    cursor.execute("""  


                    CREATE TABLE IF NOT EXISTS estoque (
                    
                    nome VARCHAR(100) NOT NULL,
                    tipo VARCHAR (100) NOT NULL,
                    quantidade INT NOT NULL,
                    preco FLOAT,
                    descricao TEXT
                
                    
                    );
                    
                    """)


@app.post("/cadastro_de_material/")


def cadastrar_material():

    conexao = conectar()

    cursor = conexao.cursor()

    cursor.execute ("""

                    INSERT INTO estoque (nome,tipo,quantidade,preco,descricao)
                    VALUES (%s,%s,%s,%s,%s);""",
                    (

                        Estoque.nome,
                        Estoque.tipo,
                        Estoque.quantidade,
                        Estoque.preco,
                        Estoque.descricao


    ))

    cursor.commit()
    cursor.close()
    conexao.close()

