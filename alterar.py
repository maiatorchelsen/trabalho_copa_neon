from conecta import get_connection
from rich.console import Console

console = Console()

def alterar_aposta():
    console.print("[bold blue]--- Alterar Aposta ---[/bold blue]")
    id_aposta = input("Informe o ID da aposta que deseja alterar: ")

    conn = get_connection()
    if not conn:
        return

    cur = conn.cursor()
    
    # Verifica se a aposta existe
    cur.execute("SELECT nome, selecao, valor FROM apostas WHERE id = %s", (id_aposta,))
    aposta = cur.fetchone()

    if not aposta:
        console.print("[bold red]Erro: Aposta não encontrada![/bold red]")
        cur.close()
        conn.close()
        return

    nome_atual, selecao_atual, valor_atual = aposta
    console.print(f"\nApostador: [magenta]{nome_atual}[/magenta]")
    console.print(f"Seleção Atual: [green]{selecao_atual}[/green] | Valor Atual: [yellow]R$ {valor_atual:.2f}[/yellow]\n")

    # Coleta novos dados (pressionar Enter mantém o atual)
    nova_selecao = input(f"Nova Seleção (ou Enter para manter '{selecao_atual}'): ").strip()
    if not nova_selecao:
        nova_selecao = selecao_atual

    novo_valor_str = input(f"Novo Valor (mínimo R$ 10 ou Enter para manter R$ {valor_atual:.2f}): ").strip()
    if novo_valor_str:
        try:
            novo_valor = float(novo_valor_str)
            if novo_valor < 10:
                console.print("[bold red]Erro: O valor mínimo é R$ 10.00. Alteração cancelada.[/bold red]")
                cur.close()
                conn.close()
                return
        except ValueError:
            console.print("[bold red]Erro: Valor inválido. Alteração cancelada.[/bold red]")
            cur.close()
            conn.close()
            return
    else:
        novo_valor = valor_atual

    # Executa a atualização no banco
    cur.execute(
        "UPDATE apostas SET selecao = %s, valor = %s WHERE id = %s",
        (nova_selecao, novo_valor, id_aposta)
    )
    conn.commit()
    
    cur.close()
    conn.close()
    console.print("[bold green]Aposta atualizada com sucesso![/bold green]")