import functions

# Opções que aparecem no menu principal
menu = ["Registar consumo", "Painel de consumo", "Estimar conta de água", "Recomendações sustentáveis", "Editar residência", "Sair"]

# Tenta carregar dados salvos de uma execução anterior
historico, residencia = functions.carregar_dados()

# Se não houver dados salvos, cadastra a residência pela primeira vez
if residencia is None:
    residencia = functions.cadastrar_residencia()

# Loop principal do programa — fica rodando até o usuário escolher "Sair"
while True:
    opcao = functions.menu(menu)
    match opcao:
        case 1:
            # Registra consumo e salva os dados atualizados
           functions.registrar_consumo(historico)
           functions.salvar_dados(historico,residencia)
        case 2:
            # Exibe o painel com estatísticas e histórico
           functions.painel_consumo(historico,residencia)
        case 3:
            # Calcula e exibe a estimativa da conta de água
           functions.estimar_conta_agua(historico)
        case 4:
            # Exibe dicas baseadas no perfil de consumo
            functions.recomendacoes_sustentaveis(historico,residencia)
        case 5:
            # Edita os dados da residência e salva
            residencia = functions.editar_residencia(residencia)
            functions.salvar_dados(historico,residencia)
        case 6:
            # Encerra o programa
            print("Saindo...  Volte sempre!")
            break