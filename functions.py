from datetime import date
from time import sleep
import json

# Salva o histórico de consumo e os dados da residência em um arquivo JSON
def salvar_dados(historico, residencia):
    dados = {
        "residencia": residencia,
        "historico": historico
    }

    with open("dados.json", "w", encoding="utf-8") as arquivo:
        json.dump(dados, arquivo, indent=4, ensure_ascii=False)

# Carrega os dados salvos do arquivo JSON
# Retorna listas vazias e None caso o arquivo ainda não exista
def carregar_dados():
    try:
        with open("dados.json", "r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)

        return dados["historico"], dados["residencia"]

    except FileNotFoundError:
        return [], None

def caixa(titulo):
    print("")
    print("┏" + "━"*68 + "┓")
    print(f"┃{titulo:^68}┃")
    print("┗" + "━"*68 + "┛")

# Imprime uma linha separadora para organizar o visual do terminal
def lin():
    (print("_" * 50))

# Lê um número inteiro do teclado com tratamento de erros
def leia_int(msg):
  while True:
    try:
        numero = int(input(msg))
    except(TypeError,ValueError):
        print("ERRO! digite um número inteiro válido.")
    else:
        return numero

# Lê um número real (float) do teclado com tratamento de erros
def leia_float(msg):
  while True:
    try:
        numero = float(input(msg))
    except(TypeError,ValueError):
        print("ERRO! digite um número real válido.")
    else:
        return numero
    
# Lê um texto do teclado e impede que o campo fique vazio
def leia_str(msg):
    while True:
      texto = str(input(msg))
      if texto.strip() == "":
        print("ERRO! Não e permitido deixar o campo vazio.")
        continue
      return texto

    
# Coleta o nome e a quantidade de moradores da residência
# Chamado apenas na primeira execução do programa
def cadastrar_residencia():
    caixa("ECOWATER".center(50))
    lin()
    residencia = {}
    residencia['nome'] = leia_str("Nome da residência: ")
    residencia['moradores'] = leia_int("Quantidade de moradores: ")
    lin()
    print("Residência cadastrada com sucesso!")
    return residencia

# Exibe o menu de opções e retorna a opção escolhida pelo usuário
def menu(menu):
    while True:
        caixa("MENU PRINCIPAL".center(50))
        lin()
        c = 1
        for elemento in menu:
            print(f"{c} - {elemento}")
            c += 1
        lin()
        opcao = leia_int("==> Escolha:")
        if opcao < 1 or opcao > len(menu):
            print("ERRO! digite uma opção válida.")
            sleep(1)
            continue
        else:
            return opcao

# Permite registrar um ou mais consumos diários em litros
# Cada registro armazena o valor e a data atual
def registrar_consumo(historico):
  while True:
    caixa("REGISTRAR CONSUMO")
    lin()
    consumo_dia = {}
    # Remove o "L" caso o usuário digite algo como "200L"
    entrada = str(input("Digite o consumo do dia em litros(L): ")).upper().replace("L", "")
    try:
        consumo_dia['consumo'] = float(entrada)
    except:
        print("ERRO! digite um consumo válido.")
        continue
    consumo_dia['data'] = date.today().strftime("%d/%m/%Y")
    historico.append(consumo_dia.copy())
    continuar = str(input("Quer registrar outro consumo? (S/N)")).strip().upper()
    # Repete até o usuário digitar S ou N
    while continuar not in("SN"):
        continuar = str(input("Quer registrar outro consumo? (S/N)")).strip().upper()
    if continuar == "N":
        lin()
        print("Registros cadastrados com sucesso!")
        return historico

# Calcula o EcoScore: nota de 0 a 100 baseada na média de consumo
# O limite ideal é 150 litros por morador por dia
def eco_score(historico,residencia):
        limite_consumo = 150 * residencia['moradores']
        total = sum(registro['consumo'] for registro in historico)
        media = total / len(historico)

        # Evita divisão por zero
        if media == 0:
            return 100
        return min((limite_consumo / media) * 100, 100)
    
# Exibe um resumo do consumo: total, média, maior, menor e EcoScore
# Também mostra todo o histórico de registros
def painel_consumo(historico, residencia):
    if len(historico) == 0:
        print("Vazio! Registre um consumo.")
        sleep(1)
        return

    caixa("PAINEL DE CONSUMO".center(50))
    lin()
    
    total = sum(registro['consumo'] for registro in historico)
    media = total / len(historico)
    maior = max(registro['consumo'] for registro in historico)
    menor = min(registro['consumo'] for registro in historico)

    print(f"Total consumido: {total:.1f}L")
    print(f"Média diária: {media:.1f}L")
    print(f"Maior consumo: {maior:.1f}L")
    print(f"Menor consumo: {menor:.1f}L")

    score = eco_score(historico,residencia)
    print(f"EcoScore: {score:.1f}")

    # Define a classificação com base na pontuação do EcoScore
    if score < 40:
        classificacao = "Crítico"
    elif score < 60:
        classificacao = "Desperdício Moderado"
    elif score < 75:
        classificacao = "Regular"
    elif score < 90:
         classificacao = "Sustentável"
    else:
        classificacao = "Excelente"
        
    print(f"Classificação: {classificacao}")
    lin()
    caixa("HISTORICO DE CONSUMO")
    lin()
    for registro in historico:
        print(f"Dia {registro['data']} - {registro['consumo']:.1f}L")
    input("\n Pressione [ENTER] para voltar ao menu...")
    

# Estima o valor da conta de água com base no consumo total registrado
# Usa faixas de tarifação progressiva (em m³)
def estimar_conta_agua(historico):
    if len(historico) == 0:
        print("Vazio! Registre um consumo.")
        sleep(1)
        return

    total = sum(registro['consumo'] for registro in historico)

    # Converte litros para metros cúbicos (1 m³ = 1000 litros)
    m3 = total / 1000

    # Aplica a tarifa de acordo com a faixa de consumo em m³
    if m3 <= 10:
        valor = 61.77

    elif m3 <= 20:
        valor = 61.77 + (m3 - 10) * 7.09

    elif m3 <= 30:
        valor = (
            61.77
            + (10 * 7.09)
            + (m3 - 20) * 10.28
        )

    else:
        valor = (
            61.77
            + (10 * 7.09)
            + (10 * 10.28)
            + (m3 - 30) * 13.37
        )

    caixa("ESTIMATIVA DA CONTA".center(50))
    lin()
    print(f"Consumo total: {total:.0f}L")
    print(f"Conta estimada: R$ {valor:.2f}")
    print("Valor estimado com base no consumo registrado.")
    print("O valor real pode variar conforme tarifas e taxas da concessionária.")
    lin()
    input("\n Pressione [ENTER] para voltar ao menu...")

# Exibe dicas sustentáveis de acordo com o EcoScore
# Também emite um alerta se o último consumo foi muito acima da média
def recomendacoes_sustentaveis(historico,residencia):
    if len(historico) == 0:
        print("Vazio! Registre um consumo.")
        sleep(1)
        return

    caixa("RECOMENDAÇÕES SUSTENTÁVEIS".center(50))
    lin()

    total = sum(registro['consumo'] for registro in historico)
    media = total / len(historico)
    ultimo_consumo = historico[-1]['consumo']
    score = eco_score(historico,residencia)

    # Exibe recomendações diferentes conforme a faixa do score
    if score < 40:
        print("❌ Consumo crítico.")
        print("• Priorize a inspeção de vazamentos.")
        print("• Reduza banhos longos.")
        print("• Suspenda usos não essenciais até normalizar.")

    elif score < 60:
        print("🚨 Desperdício moderado detectado.")
        print("• Verifique vazamentos.")
        print("• Reduza o uso de mangueiras.")
        print("• Utilize cargas completas na máquina de lavar.")

    elif score < 75:
        print("⚠ Consumo acima do ideal.")
        print("• Revise hábitos diários.")
        print("• Verifique torneiras pingando.")
        print("• Evite desperdícios durante a limpeza.")

    elif score < 90:
        print("✅ Seu consumo está bom.")
        print("• Ainda há margem para economia.")
        print("• Reduza o tempo de banho.")
        print("• Reutilize água sempre que possível.")

    else:
        print("🌱 Parabéns!")
        print("Seu consumo está eficiente.")
        print("Continue mantendo hábitos sustentáveis.")

    # Alerta se o último consumo passou 30% acima da média
    if ultimo_consumo > media * 1.3:
        lin()
        print("ALERTA DE DESPERDÍCIO")
        print(
            f"O último consumo ({ultimo_consumo:.1f}L) "
            f"está mais de 30% acima da média ({media:.1f}L)."
        )
        print("Verifique possíveis vazamentos ou desperdícios.")
    input("\n Pressione [ENTER] para voltar ao menu...")

# Permite editar o nome ou a quantidade de moradores da residência
def editar_residencia(residencia):
  while True:
    caixa("EDITAR RESIDÊNCIA")  
    print("Qual dado você quer editar?")
    lin()
    print(f"""
1 - Nome da residência: {residencia['nome']}
2 - Quantidade de moradores: {residencia['moradores']}
3 - Alterar tudo
4 - Voltar""")
    lin()
    escolha = leia_int("==> Escolha:")
    if escolha == 1:
        residencia['nome'] = leia_str("Nome da residência:")
    elif escolha == 2:
        residencia['moradores'] = leia_int("Quantidade de moradores:")
    elif escolha == 3:
         residencia['nome'] = leia_str("Nome da residência:")
         residencia['moradores'] = leia_int("Quantidade de moradores:")
    elif escolha == 4:
        break
    else:
        print("ERRO! escolha uma opção válida" )
        continue
    lin()

    print("Dados atualizados com sucesso!")
  return residencia