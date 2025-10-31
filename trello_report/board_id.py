import requests
import logging
from .config import API_KEY, TOKEN

logging.basicConfig(level=logging.INFO)

# Variáveis globais para corresponder aos imports em __init__.py
board_id = None
pendente_ID = None
andamento_ID = None
concluido_ID = None
correcao_ID = None

def selecionar_board_e_listas():
    """
    Interactively selects a Trello board and assigns list IDs based on order.
    Returns: board_id, pendente_ID, andamento_ID, concluido_ID, correcao_ID
    """
    global board_id, pendente_ID, andamento_ID, concluido_ID, correcao_ID  # Atualiza as globais
    
    # Buscar todos os boards do usuário
    url_boards = "https://api.trello.com/1/members/me/boards"
    params = {
        "key": API_KEY,
        "token": TOKEN
    }

    try:
        response = requests.get(url_boards, params=params)
        response.raise_for_status()
    except requests.RequestException as e:
        logging.error(f"Erro ao buscar boards: {e}")
        return None

    boards = response.json()

    print("Selecione um dos boards abaixo:")
    for i, board in enumerate(boards, start=1):
        print(f"{i}. Nome: {board['name']} | ID: {board['id']}")

    while True:
        try:
            escolha = int(input("\nDigite o número do board escolhido: "))
            if 1 <= escolha <= len(boards):
                board_id = boards[escolha - 1]['id']
                confirmar = input(f"ID selecionado: {board_id}. Confirmar? (s/n): ").strip().lower()
                if confirmar == 's':
                    break
                else:
                    print("Vamos tentar novamente.")
            else:
                print("Número inválido. Tente novamente.")
        except ValueError:
            print("Entrada inválida. Digite um número.")

    # Buscar listas do board selecionado
    url_listas = f"https://api.trello.com/1/boards/{board_id}/lists"
    try:
        listas_response = requests.get(url_listas, params=params)
        listas_response.raise_for_status()
    except requests.RequestException as e:
        logging.error(f"Erro ao buscar listas: {e}")
        return None

    listas = listas_response.json()

    print("\nListas encontradas:")
    for i, lista in enumerate(listas, start=1):
        print(f"{i}. Nome: {lista['name']} | ID: {lista['id']}")

    # Atribuir os IDs das listas com base na ordem esperada (assume 4 listas)
    try:
        pendente_ID = listas[0]['id']
        andamento_ID = listas[1]['id']
        concluido_ID = listas[2]['id']
        correcao_ID = listas[3]['id']
    except IndexError:
        logging.error("Erro: o board selecionado não possui listas suficientes (espera 4).")
        return None

    logging.info("IDs definidos com sucesso.")
    return board_id, pendente_ID, andamento_ID, concluido_ID, correcao_ID