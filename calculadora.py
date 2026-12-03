# Calculadora de Dose por Peso
# Projeto de estudo – não usar para decisões clínicas reais


def ler_numero(mensagem):
    """Pede um número ao usuário até receber um valor válido e maior que zero."""
    while True:
        texto = input(mensagem)
        texto = texto.replace(",", ".")
        try:
            numero = float(texto)
        except ValueError:
            print("Valor inválido. Digite apenas números, por exemplo: 70 ou 70,5")
            continue
        if numero <= 0:
            print("O valor precisa ser maior que zero.")
            continue
        return numero


def ler_forma():
    """Pergunta a forma farmacêutica: líquido ou sólido."""
    while True:
        print("\nForma farmacêutica:")
        print("1 - Líquido (solução, suspensão, xarope)")
        print("2 - Sólido (comprimido, cápsula)")
        opcao = input("Escolha 1 ou 2: ").strip()
        if opcao == "1":
            return "liquido"
        if opcao == "2":
            return "solido"
        print("Opção inválida. Digite 1 ou 2.")


def ler_sim_ou_nao(mensagem):
    """Faz uma pergunta de sim ou não e devolve True ou False."""
    while True:
        resposta = input(mensagem).strip().lower()
        if resposta in ("s", "sim"):
            return True
        if resposta in ("n", "nao", "não"):
            return False
        print("Responda com s ou n.")


def calcular_dose(peso, dose_por_kg):
    """Calcula a dose total em mg."""
    return peso * dose_por_kg


def calcular_volume(dose_total, concentracao):
    """Calcula o volume a administrar em mL."""
    return dose_total / concentracao


def calcular_comprimidos(dose_total, mg_por_unidade):
    """Calcula quantas unidades (comprimidos/cápsulas) correspondem à dose total."""
    return dose_total / mg_por_unidade


def eh_dose_possivel(quantidade, pode_partir):
    """Verifica se a quantidade pode ser administrada com a forma sólida."""
    if pode_partir:
        valor = quantidade * 2   # aceita inteiro ou meio
    else:
        valor = quantidade       # aceita só inteiro
    return abs(valor - round(valor)) < 0.01


def main():
    print("=== Calculadora de Dose por Peso ===")

    while True:
        peso = ler_numero("Peso do paciente (kg): ")
        dose_por_kg = ler_numero("Dose prescrita (mg/kg): ")
        dose_total = calcular_dose(peso, dose_por_kg)

        forma = ler_forma()

        if forma == "liquido":
            concentracao = ler_numero("Concentração do medicamento (mg/mL): ")
            volume = calcular_volume(dose_total, concentracao)

            print("\n--- Resultado ---")
            print(f"Dose total: {dose_total:.2f} mg")
            print(f"Volume a administrar: {volume:.2f} mL")

        else:
            mg_por_unidade = ler_numero("Quantos mg tem cada unidade? ")
            pode_partir = ler_sim_ou_nao("Pode ser partido ao meio (sulcado)? (s/n): ")
            quantidade = calcular_comprimidos(dose_total, mg_por_unidade)

            print("\n--- Resultado ---")
            print(f"Dose total: {dose_total:.2f} mg")
            print(f"Quantidade: {quantidade:.2f} unidade(s)")

            if not eh_dose_possivel(quantidade, pode_partir):
                if pode_partir:
                    print("A dose não corresponde a unidades inteiras ou meia unidade.")
                else:
                    print("A dose não corresponde a unidades inteiras, e esta forma não pode ser partida.")
                print("   Confirme com o prescritor ou farmacêutico.")

        print("-----------------\n")

        if not ler_sim_ou_nao("Deseja fazer outro cálculo? (s/n): "):
            print("Até logo!")
            break


main()