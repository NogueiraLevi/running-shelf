import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()

def conectar_banco():
    try:
        conn = psycopg2.connect(
            host=os.getenv("DB_HOST"),
            port=os.getenv("DB_PORT"),
            database=os.getenv("DB_NAME"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD")
        )
        print("Conexão com o banco de dados estabelecida com sucesso!")
        return conn
    except Exception as e:
        print("Erro ao conectar ao banco de dados:", e)
        return None

if __name__ == "__main__":
    conexao = conectar_banco()
    if conexao:
        conexao.close()
        print("Conexão com o banco de dados encerrada.")