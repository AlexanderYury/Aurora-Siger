# Sistema Inteligente da Colônia Aurora

O código simula um sistema de gerenciamento de uma colônia espacial. Ele organiza dados, analisa energia, faz previsões e toma decisões automáticas.


1. Organização dos Dados

O sistema guarda todas as informações da colônia em dicionários (estruturas chave-valor). É como uma ficha com campos e valores:


energia  = { "solar": 50, "eolica": 30, "nuclear": 80 ... }
clima    = { "temperatura": -40, "vento": 12 ... }
consumo  = { "habitacao": 35, "laboratorio": 40 ... }


Os setores são hierárquicos — cada setor tem seus próprios dados internos:


setores
├── habitacao  → status, ocupacao
├── laboratorio → status, pesquisas
├── suporte_vida → status, eficiencia


2. BST — Ordenando os Setores por Consumo

A BST (Árvore Binária de Busca) organiza os setores do menor para o maior consumo de energia. Funciona assim:

- Cada setor vira um nó com seu valor de consumo.
- Valores menores vão para a esquerda, maiores para a direita.
- Ao percorrer a árvore em ordem, os setores aparecem ordenados automaticamente.


Saída:
comunicacao  → 10
transporte   → 20
agricultura  → 25
habitacao    → 35
laboratorio  → 40
suporte_vida → 50



3. Previsão de Energia Eólica (Regressão Linear)

O sistema usa dados históricos de vento e energia para traçar uma reta e prever valores futuros:

python
vento_hist   = [8, 10, 12]
energia_hist = [20, 25, 30]


Com esses dados, calcula os coeficientes m (inclinação) e b (intercepto) da reta y = m*x + b. Depois aplica a fórmula com o vento atual para estimar a energia gerada.


Vento atual: 12 → Energia prevista: 30



4. Análise Energética

Compara o que a colônia gera com o que ela consome:


Geração total  = solar + eólica + nuclear = 160
Consumo total  = soma de todos os setores = 180


A partir disso, diagnostica a situação:

| Situação            | Saída
| Consumo > Geração   | ALERTA: deficit, verifica se reserva cobre
| Geração > Consumo   | SUGESTÃO: armazenar excedente
| Iguais              | Energia equilibrada

Também calcula um índice de eficiência (geração ÷ consumo × 100) e classifica o status da colônia.


5. Decisão Automática (Modo Economia)

Com base na energia total, o sistema toma decisões automáticas com prioridade:


Se energia ≤ 40  → CRÍTICO: desliga agricultura, laboratório e transporte
Se energia ≤ 50
  E consumo alto → ALERTA: pede redução de consumo
Se energia ≤ 75  → aviso de energia baixa
Caso contrário   → tudo estável

O suporte à vida e a comunicação nunca são desligados, independente da situação — são tratados como prioridade máxima.

Fluxo Geral de Execução

executar_colonia()
│
├── printBST()               → ordena setores por consumo
├── prever_energia_eolica()  → estima energia pelo vento
├── analise_de_energia()     → compara geração vs consumo
└── modo_economia()          → decide o que ligar ou desligar


Em resumo: o sistema lê os dados → analisa a situação → prevê o futuro → age automaticamente, como um piloto automático da colônia.
