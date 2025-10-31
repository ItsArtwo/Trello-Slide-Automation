from trello import TrelloClient
from .config import API_KEY, TOKEN

def get_client():
    """Retorna um cliente Trello autenticado."""
    return TrelloClient(api_key=API_KEY, token=TOKEN)

def get_board_and_lists(client, board_id: str, list_ids: dict):
    """Retorna o board e as listas."""
    board = client.get_board(board_id)
    listas = {
        nome: client.get_list(list_id)
        for nome, list_id in list_ids.items()
    }
    return board, listas