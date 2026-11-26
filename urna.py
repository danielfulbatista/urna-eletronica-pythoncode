# Urna Eletrônica Simulada - Projeto Integrador
# Sistema didático de votação em Python (terminal). Não é uma urna real.

CANDIDATOS_PREFEITO = {
    "11": {"nome": "Ana Silva", "partido": "Partido Azul"},
    "22": {"nome": "Bruno Souza", "partido": "Partido Verde"},
}

CANDIDATOS_VEREADOR = {
    "101": {"nome": "Carlos Lima", "partido": "Partido Azul"},
    "102": {"nome": "Daniela Alves", "partido": "Partido Verde"},
    "103": {"nome": "Eduardo Costa", "partido": "Partido Amarelo"},
    "104": {"nome": "Fernanda Rocha", "partido": "Partido Azul"},
    "105": {"nome": "Gabriel Santos", "partido": "Partido Roxo"},
}

VOTO_BRANCO = "BRANCO"
VOTO_NULO = "NULO"


def mostrar_candidatos(titulo, candidatos):
    print("\\n" + titulo)
    print("-" * len(titulo))
    for numero, dados in candidatos.items():
        print(f"{numero} - {dados['nome']} ({dados['partido']})")


def escolher_voto(candidatos, cargo):
    """Recebe voto, permite corrigir número inválido e sempre confirma."""
    while True:
        numero = input(f"Digite o número para {cargo} (ou 0 para branco): ").strip()

        if numero == "0":
            voto = VOTO_BRANCO
            descricao = "VOTO EM BRANCO"
        elif numero in candidatos:
            candidato = candidatos[numero]
            voto = numero
            descricao = f"{candidato['nome']} - {candidato['partido']} (número {numero})"
        else:
            print(f"Não existe candidato com o número {numero!r} para {cargo}.")
            while True:
                acao = input("Digite N para confirmar voto NULO ou C para corrigir o número: ").strip().upper()
                if acao == "N":
                    voto = VOTO_NULO
                    descricao = "VOTO NULO"
                    break
                elif acao == "C":
                    voto = None
                    break
                else:
                    print("Opção inválida. Digite N ou C.")
            if voto is None:
                continue

        print(f"\\nSua escolha: {descricao}")
        confirmar = input("Confirma este voto? (S/N): ").strip().upper()
        if confirmar == "S":
            return voto
        elif confirmar == "N":
            print("Voto não confirmado. Vamos escolher novamente.\\n")
        else:
            print("Resposta inválida. A escolha será refeita.\\n")


def inicializar_contagem(candidatos):
    return {numero: 0 for numero in candidatos}


def contar_voto(voto, contagem, totais):
    if voto in contagem:
        contagem[voto] += 1
    elif voto == VOTO_BRANCO:
        totais["brancos"] += 1
    elif voto == VOTO_NULO:
        totais["nulos"] += 1


def apurar_resultados(prefeito, vereador, totais):
    print("\\n" + "=" * 45)
    print("RESULTADO DA ELEIÇÃO")
    print("=" * 45)

    print("\\nVOTOS PARA PREFEITO:")
    for numero, quantidade in prefeito.items():
        candidato = CANDIDATOS_PREFEITO[numero]
        print(f"{numero} - {candidato['nome']} ({candidato['partido']}): {quantidade} voto(s)")

    maior = max(prefeito.values()) if prefeito else 0
    vencedores = [numero for numero, votos in prefeito.items() if votos == maior]

    if maior == 0:
        print("Nenhum candidato a prefeito recebeu votos.")
    elif len(vencedores) > 1:
        nomes = [CANDIDATOS_PREFEITO[numero]["nome"] for numero in vencedores]
        print("EMPATE para prefeito entre: " + ", ".join(nomes))
        print("Será necessário realizar segundo turno (simulação).")
    else:
        numero = vencedores[0]
        candidato = CANDIDATOS_PREFEITO[numero]
        print(f"\\nPREFEITO VENCEDOR: {candidato['nome']} ({candidato['partido']}) - número {numero}")

    print("\\nVOTOS PARA VEREADOR:")
    for numero, quantidade in vereador.items():
        candidato = CANDIDATOS_VEREADOR[numero]
        print(f"{numero} - {candidato['nome']} ({candidato['partido']}): {quantidade} voto(s)")

    # Só candidatos com pelo menos um voto participam da lista dos eleitos.
    com_votos = [(numero, votos) for numero, votos in vereador.items() if votos > 0]
    com_votos.sort(key=lambda item: (-item[1], item[0]))

    print("\\n3 VEREADORES MAIS VOTADOS (ou menos, se menos de 3 receberam votos):")
    if not com_votos:
        print("Nenhum vereador recebeu votos. Não há vereador eleito nesta simulação.")
    else:
        limite = min(3, len(com_votos))
        selecionados = com_votos[:limite]
        terceiro_total = selecionados[-1][1] if len(selecionados) == 3 else None
        # Caso haja empate no corte da terceira posição, todos empatados são exibidos.
        if terceiro_total is not None:
            selecionados = [item for item in com_votos if item[1] >= terceiro_total]
        for posicao, (numero, votos) in enumerate(selecionados, start=1):
            candidato = CANDIDATOS_VEREADOR[numero]
            print(f"{posicao}º - {candidato['nome']} ({candidato['partido']}), número {numero}: {votos} voto(s)")
        if len(selecionados) > 3:
            print("Observação: houve empate na 3ª posição; todos os empatados foram mostrados.")

    print(f"\\nVotos em branco: {totais['brancos']}")
    print(f"Votos nulos: {totais['nulos']}")
    print(f"Eleitores que votaram: {totais['eleitores']}")
    print("Fim da apuração.")


def main():
    print("=" * 45)
    print("URNA ELETRÔNICA SIMULADA - PROJETO DIDÁTICO")
    print("=" * 45)
    print("1 - Imprimir zerésima (mostrar contagem inicial zerada)")
    print("2 - Iniciar votação")
    while True:
        opcao = input("Escolha 1 ou 2: ").strip()
        if opcao == "1":
            print("\\nZERÉSIMA - contagem antes da votação")
            print("Prefeito:")
            for numero, candidato in CANDIDATOS_PREFEITO.items():
                print(f"{numero} - {candidato['nome']}: 0 voto(s)")
            print("Vereadores:")
            for numero, candidato in CANDIDATOS_VEREADOR.items():
                print(f"{numero} - {candidato['nome']}: 0 voto(s)")
            print("Brancos: 0 | Nulos: 0")
            print("\\nAgora a votação será iniciada.")
            break
        elif opcao == "2":
            break
        else:
            print("Opção inválida. Escolha 1 ou 2.")

    votos_prefeito = inicializar_contagem(CANDIDATOS_PREFEITO)
    votos_vereador = inicializar_contagem(CANDIDATOS_VEREADOR)
    totais = {"brancos": 0, "nulos": 0, "eleitores": 0}

    while True:
        print(f"\\n--- ELEITOR {totais['eleitores'] + 1} ---")
        mostrar_candidatos("CANDIDATOS A PREFEITO", CANDIDATOS_PREFEITO)
        voto_prefeito = escolher_voto(CANDIDATOS_PREFEITO, "prefeito")
        mostrar_candidatos("CANDIDATOS A VEREADOR", CANDIDATOS_VEREADOR)
        voto_vereador = escolher_voto(CANDIDATOS_VEREADOR, "vereador")

        contar_voto(voto_prefeito, votos_prefeito, totais)
        contar_voto(voto_vereador, votos_vereador, totais)
        totais["eleitores"] += 1

        print("\\nEleitor finalizou os votos.")
        while True:
            continuar = input("1 - Continuar eleição (próximo eleitor) | 2 - Finalizar eleição: ").strip()
            if continuar == "1":
                break
            elif continuar == "2":
                apurar_resultados(votos_prefeito, votos_vereador, totais)
                return
            else:
                print("Opção inválida. Digite 1 ou 2.")


if __name__ == "__main__":
    main()
