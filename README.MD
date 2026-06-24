
## 🏆 Sistema de Apostas - Copa do Mundo 2026

Este é um sistema em linha de comando (CLI) desenvolvido em Python para gerenciar e simular apostas sobre qual seleção será a campeã da Copa do Mundo de 2026. 
Os dados são armazenados de forma persistente em um banco de dados PostgreSQL hospedado no Neon DB.
A interface utiliza a biblioteca rich para exibir menus amigáveis e tabelas formatadas diretamente no terminal.

## 🚀 Funcionalidades
Incluir Aposta: Cadastra um novo apostador, sua seleção escolhida e o valor apostado (validação de valor mínimo de R$ 10,00).
Listar Apostas: Exibe todas as apostas salvas no banco de dados ordenadas alfabeticamente pelo nome do apostador.Alterar Aposta: Permite editar a seleção ou o valor de uma aposta existente informando o ID.
Excluir Aposta: Remove permanentemente uma aposta do banco de dados através do ID.
Simular Resultado: Lê o nome da seleção campeã e calcula o prêmio de cada vencedor de forma proporcional ao valor que ele apostou em relação ao montante total acumulado.

## 📁 Estrutura do Projeto

O projeto foi modularizado separando cada responsabilidade em um arquivo diferente:

Plaintext
├── config.py          # Armazena a string de conexão do Neon DB
├── conecta.py         # Configura a conexão e inicializa a tabela no banco
├── incluir.py         # Função para cadastrar uma nova aposta
├── listar.py          # Função para listar apostas usando tabelas Rich
├── alterar.py         # Função para atualizar dados de uma aposta
├── excluir.py         # Função para deletar uma aposta
├── simular.py         # Função que calcula o rateio proporcional do prêmio
└── main.py            # Arquivo principal que executa o menu do sistema


## 🛠️ Pré-requisitos e Configuração1. 
Instalar as DependênciasAntes de rodar a aplicação, você precisa instalar as bibliotecas necessárias. Abra o terminal e execute:Bashpip install psycopg2-binary rich

2. Configurar o Banco de Dados (Neon)No arquivo config.py, adicione a sua string de conexão obtida diretamente no painel do Neon:
Python# config.py
`DB_URL = "postgresql://usuario:senha@seu-cluster.neon.tech/neondb?sslmode=require"`


## 🖥️ Como Executar o Projeto
Abra o terminal e navegue até a pasta onde os arquivos estão salvos:Bashcd caminho/da/pasta/do/projeto
Execute o arquivo principal do menu:Bashpython main.py

## 🧮 Lógica de Divisão do Prêmio
A simulação de resultado adota uma divisão proporcional às cotas:
O sistema soma todo o dinheiro apostado no banco de dados (o montante total).Soma-se apenas o valor apostado por quem escolheu a seleção vencedora.
Cada vencedor recebe uma fatia do montante total baseada na sua porcentagem de participação dentro do grupo de ganhadores.