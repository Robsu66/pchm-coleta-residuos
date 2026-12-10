import contextlib
import io
import statistics

from dados_matriz import matriz_distancias, nomes_pontos
from algoritmo_genetico import rota_algoritmo_genetico

indice_garagem = nomes_pontos.index("Garagem")
indice_lixao = nomes_pontos.index("Lixão")

PADRAO = dict(tamanho_populacao=100, geracoes=300, tamanho_torneio=3, elitismo=2, taxa_mutacao=0.1)
SEMENTES = range(100)


def rodar(hiperparametros):
    custos = []
    for semente in SEMENTES:
        with contextlib.redirect_stdout(io.StringIO()):
            _, custo = rota_algoritmo_genetico(
                matriz_distancias, nomes_pontos, indice_garagem, indice_lixao,
                semente=semente, **hiperparametros,
            )
        custos.append(float(custo))
    return custos


def testar_parametro(nome, valores):
    print(f"\n=== {nome} (demais hiperparâmetros no padrão) ===")
    for valor in valores:
        hiperparametros = {**PADRAO, nome: valor}
        custos = rodar(hiperparametros)
        media = statistics.mean(custos)
        desvio = statistics.pstdev(custos)
        melhor_semente = SEMENTES[custos.index(min(custos))]
        print(f"{nome}={valor}: média={media:.0f}m  melhor={min(custos):.0f}m (semente={melhor_semente})  pior={max(custos):.0f}m  desvio={desvio:.0f}")


if __name__ == "__main__":
    testar_parametro("tamanho_populacao", [50, 100, 200])
    testar_parametro("geracoes", [150, 300, 500])
    testar_parametro("taxa_mutacao", [0.05, 0.1, 0.2, 0.3])
    testar_parametro("tamanho_torneio", [2, 3, 5])
    testar_parametro("elitismo", [1, 2, 5])