API_KEY = 'Sua api key'
TOKEN = 'Seu token'

# ⚙ Modo de seleção
# Se True, o programa pergunta qual board usar
# Se False, usa os IDs fixos abaixo
SELECIONAR_BOARD_MANUALMENTE = True

# 📌 IDs fixos (usados se SELECIONAR_BOARD_MANUALMENTE = False)
BOARD_ID_FIXO = 'ID_DO_BOARD_AQUI'
LIST_IDS_FIXOS = {
    "pendente": "ID_LISTA_PENDENTE",
    "andamento": "ID_LISTA_ANDAMENTO",
    "concluido": "ID_LISTA_CONCLUIDO",
    "correcao": "ID_LISTA_CORRECAO"
}

# Adicionados para corresponder aos imports em __init__.py
BOARD_ID = BOARD_ID_FIXO
LIST_IDS = LIST_IDS_FIXOS