import fastapi

from fastapi import HTTPException

from banco import conectar

from pydantic import BaseModel

app = fastapi.FastAPI()

#--___________ class e funcoes do programa de distribuicao#
class Pedidos(BaseModel):

    nome_do_material: str
    tipo_do_material: str    
    quantidade_do_material: int



@app.post("/tabela_de_distribuicao/")
def cadastrar_tabela_distribuicao():

        conexao = conectar()

        cursor = conexao.cursor()

        cursor.execute("""          

                        CREATE TABLE IS NOT EXISTS distribuicao(
                                id INT PRIMARY KEY AUTO_INCREMENT,
                                nome_material VARCHAR(100),
                                tipo_material VARCHAR(100),
                                quantidade_material INT        
                                

""")
        

@app.post("/material_distribuicao/")
def cadastrar_material_distribuicao(cadastro: Pedidos):
    
    conexao = conectar()
    
    cursor = conexao.cursor()

    cursor.execute("""

                    INSERT INTO distrbuicao (nome_material, tipo_material,quantidade_material)
                    VALUES (%s,%s,%s);""",
                    (
                        cadastro.nome_material,
                        cadastro.tipo_material,
                        cadastro.quantidade_material

                         
                    )

)
    conexao.commit()
    cursor.close()
    conexao.close()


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
    conexao.commit()
    cursor.close()
    conexao.close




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

#-- _______________________acima codigo de distruicao#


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
    conexao.commit()
    cursor.close()
    conexao.close()


@app.post("/cadastro_de_material/")
def cadastrar_material(cadastro1: Estoque):

    conexao = conectar()

    cursor = conexao.cursor()

    cursor.execute ("""

                    INSERT INTO estoque (nome,tipo,quantidade,preco,descricao)
                    VALUES (%s,%s,%s,%s,%s);""",
                    (

                        cadastro1.nome,
                        cadastro1.tipo,
                        cadastro1.quantidade,
                        cadastro1.preco,
                        cadastro1.descricao


    ))

    conexao.commit()
    cursor.close()
    conexao.close()

@app.get("/visualizar_estoque/")
def visualizar():
    conexao = conectar()

    cursor = conexao.cursor()

    cursor.execute("""      

                    SELECT * FROM estoque;



""") 
    return cursor.fetchall()
    