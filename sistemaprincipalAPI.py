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
#  nessa tabla vai ficar os materiais cadastrados#
        conexao = conectar()

        cursor = conexao.cursor()
        cursor.execute("SHOW TABLES LIKE 'distribuicao'")
        tabela_existe = cursor.fetchone()

    
        

        if tabela_existe is not None:
             raise HTTPException(status_code=409,
                                        detail="Tabela ja existe"
                                        ) 
            
        else:
            cursor.execute("""

                        CREATE TABLE IF IS NOT EXISTS distribuicao
                        
                        (
                                id INT PRIMARY KEY AUTO_INCREMENT,
                                nome_material VARCHAR(100),
                                tipo_material VARCHAR(100),
                                quantidade_material INT  

                                );      
""")
        conexao.commit()
        cursor.close()
        conexao.close()
        return "mensagem: Tabela criada com sucesso!"
        
    

@app.put ("/material_distribuicao/{id}")
def atualizar_material(id: int, atualizacao = Pedidos):
    conexao = conectar()

    cursor = conexao.cursor()

    cursor.execute ("""

                    UPDATE distribuicao
                    SET quantidade_material = quantidade_material - %s
                    WHERE id = %s;""", (atualizacao.quantidade_do_material, id)
                    
                    )
    
    conexao.commit()
    cursor.close()
    conexao.close()
    return "mensagem: alteração concluída"
        


@app.post("/material_distribuicao/")
def cadastrar_material_distribuicao(cadastro: Pedidos):
    if cadastro is None:
        raise HTTPException(status_code=404,
                            detail="Falta informações")
    else:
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
    return "mensagem: Material cadastrado com sucesso!"


@app.post("/tabela_de_pedidos/")
def cadastrar_tabela():

    conexao = conectar()

    cursor = conexao.cursor()
    comando = ("""SHOW TABLE LIKE 'pedido'""")
    resposta = cursor.fetchone(comando)
    tabela_existente = resposta

    if tabela_existente is not None:
        raise HTTPException(status_code=409,
                            detail= "Tabela ja existe")
    else:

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
    return "mensagem: Tabela criada com sucesso!"



@app.post("/pedidos/")

def cadastrar_pedido(
    
    pedido: Pedidos
    
    ):

    if pedido is None:
        raise HTTPException(status_code=404,
                            detail= "nenhum pedido cadastrado")
    else:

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
    return "mensagem: Pedido enviado com sucesso!"


app.get("/visualizar_pedidos/")
def ver_pedidos():
    conexao1 = conectar()

    cursor1 = conexao1.cursor()

    comando = "SELECT * FROM pedido;"
    cursor1.execute(comando)
    pedidos = cursor1.fetchall()

    if pedidos is None:
        raise HTTPException(status_code=404,
                            detail="Nnehum pedido")
    else:

        cursor1.close()
        conexao1.close()

    return pedidos

    

@app.get("/visualizar_material/")
def visualizar_material():
    conexao = conectar()

    cursor = conexao.cursor()

    comando = ("""


                    SELECT * FROM distribuicao;

""")
    visualizar = cursor.fetchall()
    if visualizar is None:
        raise HTTPException(status_code=404,
                            detail= "Nnheum material cadastrado")
    else:   
        cursor.execute(comando)

        conexao.close()

    return visualizar
    

    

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

    comando = ("""SHOW TABLE LIKE 'estoque'""")
    cursor.execute(comando)
    tabela_existente = cursor.fetchone()

    if tabela_existente is not None:
        raise HTTPException(status_code=409,
                            detail= "tabela ja existe")
    else:

        comando = ("""  


                        CREATE TABLE IF NOT EXISTS estoque (
                        
                        nome VARCHAR(100) NOT NULL,
                        tipo VARCHAR (100) NOT NULL,
                        quantidade INT NOT NULL,
                        preco FLOAT,
                        descricao TEXT
                    
                        
                        );
                        
                        """)
    cursor.execute(comando)
    conexao.commit()
    conexao.close()
    return "mensagem: realizado com sucesso"


@app.post("/cadastro_de_material/")
def cadastrar_material(cadastro1: Estoque):

    if cadastro1 is None:
        raise HTTPException(status_code=404,
                            detail= "nenhum dado enviado")
    else:

        conexao = conectar()

        cursor = conexao.cursor()

        comando = ("""

                        INSERT INTO estoque (nome,tipo,quantidade,preco,descricao)
                        VALUES (%s,%s,%s,%s,%s);""",
                        (

                            cadastro1.nome,
                            cadastro1.tipo,
                            cadastro1.quantidade,
                            cadastro1.preco,
                            cadastro1.descricao


    ))

    cursor.execute(comando)
    conexao.commit()
    cursor.close()
    conexao.close()
    return "mensagem: realizado com sucesso"


@app.get("/visualizar_estoque/")
def visualizar():
    conexao = conectar()

    cursor = conexao.cursor()

    comando = ("""      

                    SELECT * FROM estoque;
""") 
    dados = cursor.execute(comando)
    dados_existentes = cursor.fetchall(dados)
    if dados_existentes is None:
        raise HTTPException(status_code=404,
                            detail= "Nnehum material cadastrado")
    return dados_existentes



@app.get("/visualizar_nome_tipo_estoque/")
def visualizar():
    conexao = conectar()

    cursor = conexao.cursor()

    comando = ("""      

                    SELECT nome, tipo FROM estoque;



""") 
    dados = cursor.execute(comando)
    dados_existentes = cursor.fetchall(dados)
    if dados_existentes is None:
        raise HTTPException (status_code=404,
                             detail= "nenhum material e tipo do material cadastrado")
    return dados_existentes


@app.get("/visualizar_nome_quantidade_estoque/")
def visualizar():
    conexao = conectar()

    cursor = conexao.cursor()

    comando = ("""      

                    SELECT nome, quantidade FROM estoque;



""") 
    dados = cursor.execute(comando)
    dados_existentes = cursor.fetchall(dados)
    if dados_existentes is None:
        raise HTTPException (status_code=404,
                             detail= "nenhum material e quantidade cadastrado")
    
    