import psycopg2
from config import DB_URL
from rich.console import Console

console = Console()

def get_connection():
    try:
        conn = psycopg2.connect(DB_URL)
        return conn
    except Exception as e:
        console.print(f"[bold red]Erro ao conectar ao banco de dados: {e}[/bold red]")
        return None

def inicializar_banco():
    conexao = get_connection()
    if not conexao:
        return

    try:
        cursor = conexao.cursor()
        sql_tabela = """
        CREATE TABLE IF NOT EXISTS apostas (
            id SERIAL PRIMARY KEY,
            nome VARCHAR(100) NOT NULL,
            selecao VARCHAR(100) NOT NULL,
            valor NUMERIC(10, 2) NOT NULL,
            CONSTRAINT valor_minimo CHECK (valor >= 10.00)
        )"""
        cursor.execute(sql_tabela)
        conexao.commit()
        cursor.close()
    except Exception as e:
        console.print(f"[bold red]Erro ao criar tabela: {e}[/bold red]")
    finally:
        conexao.close()

