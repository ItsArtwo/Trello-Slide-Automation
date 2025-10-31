import time
import logging

from trello_report.config import (
    API_KEY, TOKEN,
    SELECIONAR_BOARD_MANUALMENTE,
    BOARD_ID_FIXO, LIST_IDS_FIXOS
)

from trello_report.board_id import selecionar_board_e_listas

from trello_report import (
    get_client,
    get_board_and_lists,
    coletar_dados_membros,
    gerar_apresentacao
)

logging.basicConfig(level=logging.INFO)

def main():
    start_time = time.time()

    if SELECIONAR_BOARD_MANUALMENTE:
        result = selecionar_board_e_listas()  # Corrigido: sem argumentos
        if result is None:
            logging.error("Falha ao selecionar board e listas.")
            return
        board_id, pendente_ID, andamento_ID, concluido_ID, correcao_ID = result
        list_ids = {
            "pendente": pendente_ID,
            "andamento": andamento_ID,
            "concluido": concluido_ID,
            "correcao": correcao_ID
        }
    else:
        board_id = BOARD_ID_FIXO
        list_ids = LIST_IDS_FIXOS

    try:
        client = get_client()
        board, listas = get_board_and_lists(client, board_id, list_ids)
        membros, dados_membros, totais = coletar_dados_membros(client, board, list_ids)
        gerar_apresentacao(membros, dados_membros, totais)
    except Exception as e:
        logging.error(f"Erro durante a execução: {e}")
        return

    end_time = time.time()
    logging.info(f"Relatório gerado com sucesso em {end_time - start_time:.2f} segundos")

if __name__ == "__main__":
    main()
