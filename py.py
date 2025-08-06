def calcular_imc(peso, altura):
    return peso / (altura ** 2)

def recomendar_dieta(dados):
    if dados['objetivo'] == 'emagrecimento':
        return "Recomendada dieta hipocalórica, com foco em proteínas magras e vegetais."
    elif dados['objetivo'] == 'ganho de massa':
        return "Recomendada dieta hipercalórica, rica em proteínas e carboidratos complexos."
    elif dados['objetivo'] == 'manutenção':
        return "Recomendada dieta equilibrada com todos os macros bem distribuídos."
    
    return "Objetivo não identificado."

def verificar_restricoes(dados):
    restricoes = dados['restricoes']
    mensagens = []

    if 'lactose' in restricoes:
        mensagens.append("Evitar laticínios. Utilizar leite vegetal.")
    if 'gluten' in restricoes:
        mensagens.append("Evitar trigo, cevada e centeio.")
    if 'diabetes' in dados['condicoes']:
        mensagens.append("Evitar açúcares simples. Preferir alimentos com baixo índice glicêmico.")

    return mensagens

def iniciar_assistente():
    dados = {
        'nome': input("Nome: "),
        'idade': int(input("Idade: ")),
        'sexo': input("Sexo (M/F): "),
        'peso': float(input("Peso (kg): ")),
        'altura': float(input("Altura (m): ")),
        'restricoes': input("Restrições alimentares (ex: lactose, gluten) - separadas por vírgula: ").lower().split(','),
        'condicoes': input("Condições de saúde (ex: diabetes, hipertensão) - separadas por vírgula: ").lower().split(','),
        'objetivo': input("Objetivo (emagrecimento, ganho de massa, manutenção): ").lower(),
    }

    imc = calcular_imc(dados['peso'], dados['altura'])
    print(f"\n{dados['nome']}, seu IMC é: {imc:.2f}")

    print("\n📌 Recomendação de dieta:")
    print(recomendar_dieta(dados))

    print("\n⚠️ Cuidados com base nas suas restrições e condições de saúde:")
    for msg in verificar_restricoes(dados):
        print("- " + msg)


iniciar_assistente()
