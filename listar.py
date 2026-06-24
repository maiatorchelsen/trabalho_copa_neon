from conecta import get_connection
from rich.console import Console
from rich.table import Table

console = Console()

def listar_apostas():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, nome, selecao, valor FROM apostas ORDER BY nome")
    apostas = cur.fetchall()
    cur.close()
    conn.close()

    table = Table(title="Apostas da Copa do Mundo 2026")
    table.add_column("ID", justify="right", style="cyan")
    table.add_column("Nome", style="magenta")
    table.add_column("Seleção", style="green")
    table.add_column("Valor (R$)", justify="right", style="yellow")

    for aposta in apostas:
        table.add_row(str(aposta[0]), aposta[1], aposta[2], f"{aposta[3]:.2f}")
    
    console.print(table)