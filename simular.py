from conecta import get_connection
from rich.console import Console
from rich.table import Table

console = Console()

def simular_resultado():
    campea = input("Qual seleção foi a campeã? ").strip()
    
    conn = get_connection()
    cur = conn.cursor()
    
    # Buscar todas as apostas para calcular o total acumulado
    cur.execute("SELECT valor FROM apostas")
    todas = cur.fetchall()
    total_geral = sum(a[0] for a in todas)

    # Buscar vencedores
    cur.execute("SELECT nome, valor FROM apostas WHERE LOWER(selecao) = LOWER(%s)", (campea,))
    vencedores = cur.fetchall()
    
    cur.close()
    conn.close()

    if not vencedores:
        console.print(f"[bold yellow]Ninguém apostou na {campea}. O prêmio acumulou![/bold yellow]")
        return

    total_vencedores = sum(v[1] for v in vencedores)
    
    table = Table(title=f"Resultado: {campea.upper()} Campeã!")
    table.add_column("Vencedor", style="magenta")
    table.add_column("Aposta (R$)", justify="right")
    table.add_column("Prêmio Proporcional (R$)", justify="right", style="bold green")

    for nome, valor in vencedores:
        # Cálculo: (Aposta Individual / Total Apostado na Seleção) * Total Geral
        premio = (valor / total_vencedores) * total_geral
        table.add_row(nome, f"{valor:.2f}", f"{premio:.2f}")

    console.print(table)