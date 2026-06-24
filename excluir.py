from conecta import get_connection
from rich.console import Console

console = Console()

def excluir_aposta():
    id_aposta = input("Informe o ID da aposta que deseja excluir: ")
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM apostas WHERE id=%s", (id_aposta,))
    conn.commit()
    cur.close()
    conn.close()
    console.print("[bold red]Aposta removida![/bold red]")