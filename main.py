# ==========================================
# SISTEMA INTELIGENTE DA COLÔNIA AURORA
# ==========================================

# ------------------------------
# Dados Energéticos
# ------------------------------
energia = {
    "solar": 50,
    "eolica": 30,
    "nuclear": 80,
    "baterias": 20,
    "reserva_energia": 40
}

# ------------------------------
# Dados Climáticos
# ------------------------------
clima = {
    "temperatura": -40,
    "vento": 12,
    "umidade": 18,
    "tempestade": False,
    "radiacao_solar": 75
}

# ------------------------------
# Consumo por Setor
# ------------------------------
consumo = {
    "habitacao": 35,
    "laboratorio": 40,
    "agricultura": 25,
    "comunicacao": 10,
    "suporte_vida": 50,
    "transporte": 20
}

# ------------------------------
# Reservas da Colônia
# ------------------------------
reservas = {
    "agua": 5000,
    "oxigenio": 3000,
    "comida": 2500,
    "combustivel": 1200,
    "medicamentos": 450
}

# ------------------------------
# Setores da Colônia
# ------------------------------

setores = {
    "habitacao": {
        "status": "ativo",
        "ocupacao": 85
    },

    "laboratorio": {
        "status": "ativo",
        "pesquisas": 12
    },

    "agricultura": {
        "status": "ativo",
        "producao": 70
    },

    "comunicacao": {
        "status": "ativo",
        "sinal": 95
    },

    "suporte_vida": {
        "status": "essencial",
        "eficiencia": 100
    },

    "transporte": {
        "status": "manutencao",
        "veiculos_ativos": 4
    }
}

# ------------------------------
# BST
# ------------------------------

class Node:
    def __init__(self, setor, valor):
        self.setor = setor
        self.valor = valor
        self.esquerda = None
        self.direita = None

def inserir(raiz, setor, valor):

    if raiz is None:
        return Node(setor, valor)

    if valor < raiz.valor:
        raiz.esquerda = inserir(raiz.esquerda, setor, valor)

    else:
        raiz.direita = inserir(raiz.direita, setor, valor)

    return raiz

def em_ordem(raiz):

    if raiz is not None:

        em_ordem(raiz.esquerda)

        print(f"{raiz.setor} -> Consumo: {raiz.valor}")

        em_ordem(raiz.direita)


def printBST():
    raiz = None
    for setor, valor in consumo.items():
        raiz = inserir(raiz, setor, valor)
    print("\n=== SETORES ORDENADOS POR CONSUMO ===\n")
    em_ordem(raiz)

# ==========================================
# FUNÇÃO DE PREVISÃO
# ==========================================

def prever_energia_eolica(vento_atual):
    """
    Regressão linear simples:
    vento -> energia eólica

    Dados históricos organizados em listas:
    vento =   [8, 10, 12]
    energia = [20, 25, 30]

    A reta (y = m*x + b) é ajustada a partir dos dados históricos.
    """

    # Dados históricos
    vento_hist   = [8, 10, 12]
    energia_hist = [20, 25, 30]

    # Cálculo dos coeficientes da regressão linear (mínimos quadrados)
    n       = len(vento_hist)
    soma_x  = sum(vento_hist)
    soma_y  = sum(energia_hist)
    soma_xy = sum(vento_hist[i] * energia_hist[i] for i in range(n))
    soma_x2 = sum(v**2 for v in vento_hist)

    m = (n * soma_xy - soma_x * soma_y) / (n * soma_x2 - soma_x**2)
    b = (soma_y - m * soma_x) / n

    print(f"\n  Coeficiente angular (m): {round(m, 2)}")
    print(f"  Intercepto (b):          {round(b, 2)}")
    print(f"  Fórmula ajustada:        y = {round(m, 2)}x + {round(b, 2)}")

    energia_prevista = m * vento_atual + b
    return round(energia_prevista)


# ==========================================
# FUNÇÃO DE ANÁLISE ENERGÉTICA - MARCOS
# ==========================================

def analise_de_energia():

    geracao_total = (
        energia["solar"] +
        energia["eolica"] +
        energia["nuclear"]
    )

    consumo_total = sum(consumo.values())

    reserva_total = (
        energia["baterias"] +
        energia["reserva_energia"]
    )

    diferenca = geracao_total - consumo_total

    print("\n========== ANÁLISE ENERGÉTICA ==========")
    print(f"\nSolar:          {energia['solar']}")
    print(f"Eólica:         {energia['eolica']}")
    print(f"Nuclear:        {energia['nuclear']}")
    print(f"\nGeração total:  {geracao_total}")
    print(f"Consumo total:  {consumo_total}")
    print(f"Reserva:        {reserva_total}")

    print("\n- Consumo por setor")
    for setor, valor in consumo.items():
        print(f"  {setor}: {valor}")

    print("\n- Diagnóstico")

    if consumo_total > geracao_total:
        deficit = abs(diferenca)
        print(f"ALERTA: consumo maior que geração!")
        print(f"Déficit: {deficit}")
        if reserva_total >= deficit:
            print(f"Reserva suficiente para cobrir o déficit.")
        else:
            print(f"CRÍTICO: reserva insuficiente! Faltam {deficit - reserva_total}.")

    elif geracao_total > consumo_total:
        print(f"SUGESTÃO: armazenar energia excedente.")
        print(f"Excedente: {diferenca} unidades disponíveis para reserva.")

    else:
        print("Energia equilibrada.")

    print("\n- Eficiência")
    eficiencia = round((geracao_total / consumo_total) * 100, 1)
    print(f"Índice geração/consumo: {eficiencia}%")

    if eficiencia < 80:
        print("STATUS: situação crítica.")
    elif eficiencia < 100:
        print("STATUS: atenção necessária.")
    elif eficiencia < 130:
        print("STATUS: operação estável.")
    else:
        print("STATUS: geração excedente alta — considere expandir reservas.")

    return geracao_total, consumo_total


# ==========================================
# FUNÇÃO DE DECISÃO AUTOMÁTICA - MURILLO
# ==========================================

def modo_economia(energia_total, consumo_total):

    print("\n========== STATUS ENERGÉTICO ==========")

    # PRIORIDADE DOS ALERTAS
    if energia_total <= 40:
        print("ALERTA: ENERGIA CRÍTICA!")

    elif energia_total <= 50 and consumo_total >= 50:
        print("ALERTA: ENERGIA BAIXA!")
        print("REDUZA O CONSUMO!")

    elif energia_total <= 75:
        print("ENERGIA BAIXA.")

    else:
        print("Energia estável.")

    # SISTEMAS DA COLÔNIA
    transporte = True
    comunicacao = True
    suporte_vida = True
    agricultura = True
    laboratorio = True
    habitacao = True

    # MODO ECONOMIA
    if energia_total <= 40:

        agricultura = False
        laboratorio = False
        transporte = False

        print("\n--- MODO ECONOMIA ATIVADO ---")

    # STATUS DOS SISTEMAS
    print("\n========== SISTEMAS ==========")

    print("Comunicação:",
          "Ligado" if comunicacao else "Desligado")

    print("Suporte à vida:",
          "Ligado" if suporte_vida else "Desligado")

    print("Agricultura:",
          "Ligado" if agricultura else "Desligado")

    print("Laboratório:",
          "Ligado" if laboratorio else "Desligado")

    print("Habitação:",
          "Ligado" if habitacao else "Desligado")

    print("Transporte:",
          "Ligado" if transporte else "Desligado")


# ==========================================
# EXECUÇÃO PRINCIPAL
# ==========================================

def executar_colonia():

    print("===================================")
    print("SISTEMA INTELIGENTE DA COLÔNIA")
    print("===================================")

    # BST
    printBST()

    # PREVISÃO DE ENERGIA
    vento_atual = clima["vento"]

    previsao = prever_energia_eolica(vento_atual)

    print("\n========== PREVISÃO ==========")
    print(f"Velocidade do vento: {vento_atual}")
    print(f"Energia eólica prevista: {previsao}")

    # ANÁLISE DE ENERGIA
    geracao_total, consumo_total = analise_de_energia()

    # DECISÃO AUTOMÁTICA
    modo_economia(
        geracao_total,
        consumo_total
    )


# INICIAR SISTEMA
executar_colonia()