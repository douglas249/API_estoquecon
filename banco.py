import mysql.connector

def conectar():
    conexao = mysql.connector.connect(  
       host="127.0.0.1",
       database="estoquecon",
       user="root",
       password="douglas@@123",
       port=3306


    )
    return conexao