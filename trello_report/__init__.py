from .config import BOARD_ID, LIST_IDS
from .trello_client import get_client, get_board_and_lists
from .report_builder import coletar_dados_membros
from .slide_generator import gerar_apresentacao
from .board_id import board_id, pendente_ID, andamento_ID, concluido_ID, correcao_ID
__all__ = [
    "BOARD_ID",
    "board_id",
    "pendente_ID",
    "andamento_ID",
    "concluido_ID",
    "correcao_ID",
    "LIST_IDS",
    "get_client",
    "get_board_and_lists",
    "coletar_dados_membros",
    "gerar_apresentacao"
]
