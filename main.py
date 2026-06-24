from conecta import inicializar_banco
from incluir import incluir_aposta
from listar import listar_apostas
from alterar import alterar_aposta
from excluir import excluir_aposta
from simular import simular_resultado
from rich.console import Console
from rich.panel import Panel

console = Console()

def menu():
    inicializar_banco()
    while True:
        console.print(Panel.fit(
            "[1] Incluir Aposta\n"
            "[2] Listar Apostas\n"
            "[3] Alterar Aposta\n"
            "[4] Excluir Aposta\n"
            "[5] Simular Resultado\n"
            "[0] Sair",
            title="Copa do Mundo 2026 - Apostas"
        ))
        
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            incluir_aposta()
        elif opcao == "2":
            listar_apostas()
        elif opcao == "3":
            alterar_aposta()
        elif opcao == "4":
            excluir_aposta()
        elif opcao == "5":
            simular_resultado()
        elif opcao == "0":
            console.print("[bold blue]Até logo![/bold blue]")
            break
        else:
            console.print("[bold red]Opção inválida![/bold red]")

if __name__ == "__main__":
    menu()
