def gerar_checklist(processo):  # <- colado na margem
    if processo == "produção":
        return ["1. EPI sendo usado?", "2. Máquina limpa?", "3. Lote identificado?"]
    elif processo == "escritório":
        return ["1. Documento salvo?", "2. Email respondido?", "3. Mesa organizada?"]
    else:
        return ["Processo não encontrado"]
print("Olá! Eu sou o robô do Checklist")
processo = input("Digite: produção ou escritório: ")

lista = gerar_checklist(processo)
print("\n--- SEU CHECKLIST ---")
for item in lista:
    print(item)