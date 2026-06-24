from conecta import get_connection
from rich.console import Console
console = Console()


def incluir_aposta():
    console.print("[bold blue]--- Incluir Nova Aposta ---[/bold blue]")
    nome = input("Nome do Apostador: ")
    selecao = input("Seleção Campeã: ")
    valor = float(input("Valor da Aposta (mínimo R$ 10): "))

    if valor < 10:
        console.print("[bold red]Erro: O valor mínimo é R$ 10.00[/bold red]")
        return

    conn = get_connection()
    cur = conn.cursor()
    cur.execute("INSERT INTO apostas (nome, selecao, valor) VALUES (%s, %s, %s)", (nome, selecao, valor))
    conn.commit()
    cur.close()
    conn.close()
    
    console.print("[bold green]Aposta cadastrada com sucesso![/bold green]")