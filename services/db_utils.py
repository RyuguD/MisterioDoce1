import sqlite3
import os

DATABASE_URL = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'misteriodoce.db')

def conectar():
    """Estabelece conexão com o banco de dados SQLite."""
    try:
        conn = sqlite3.connect(DATABASE_URL)
        conn.row_factory = sqlite3.Row  # Para acessar colunas por nome
        return conn
    except sqlite3.Error as e:
        print(f"Erro ao conectar ao SQLite: {e}")
        raise

def execute_query(query, params=None, fetch_one=False):
    """Executa uma consulta SQL e retorna os resultados."""
    conexao = conectar()
    cursor = conexao.cursor()
    try:
        cursor.execute(query, params if params else ())
        if query.strip().upper().startswith("SELECT"):
            if fetch_one:
                return cursor.fetchone()
            return cursor.fetchall()
        else:
            conexao.commit()
            return cursor.lastrowid # Retorna o ID do último item inserido para operações de INSERT
    except sqlite3.Error as e:
        print(f"Erro ao executar query: {e}")
        print(f"Query: {query}")
        if params:
            print(f"Params: {params}")
        # Não relançar o erro aqui para permitir que a aplicação continue, 
        # mas idealmente deveria haver um tratamento de erro mais robusto.
        return None 
    finally:
        cursor.close()
        conexao.close()

def insert_data(query, params):
    """Insere dados no banco de dados."""
    return execute_query(query, params)

