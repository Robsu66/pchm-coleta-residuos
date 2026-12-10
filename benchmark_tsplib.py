import contextlib
import io
import random
import time

import numpy as np
import tsplib95

from vizinho_mais_proximo import rota_vizinho_mais_proximo
from cheapest_insertion import rota_aresta_mais_baratas
from algoritmo_genetico import rota_algoritmo_genetico
from dois_opt import rota_2opt
from utils import validar_caminho

PASTA_INSTANCIAS = "tsplib_instances"
SEMENTE_PADRAO = 42

INSTANCIAS = {
    "br17": 39, "ftv33": 1286, "ftv35": 1473, "ftv38": 1530, "p43": 5620,
    "ftv44": 1613, "ftv47": 1776, "ry48p": 14422, "ft53": 6905, "ftv55": 1608,
    "ftv64": 1839, "ft70": 38673, "ftv70": 1950, "kro124p": 36230,
    "ftv170": 2755, "rbg323": 1326, "rbg358": 1163, "rbg403": 2465, "rbg443": 2720,
}

def ler_instancia_atsp(caminho_arquivo):
    problema = tsplib95.load(caminho_arquivo)
    nos = list(problema.get_nodes())
    n = len(nos)

    matriz = np.array([[problema.get_weight(nos[i], nos[j]) for j in range(n)]
                       for i in range(n)])
    nomes_pontos = [str(no) for no in nos]
    return nomes_pontos, matriz

def escolher_extremos(num_pontos, sementes):
    gerador = random.Random(sementes)
    indice_inicio, indice_fim = gerador.sample(range(num_pontos), 2)
    return indice_inicio, indice_fim

def rodar_heuristicas(nomes_pontos, matriz, indice_inicio, indice_fim, semente):
    resultados = []

    def executar(nome_heuristica, funcao):
        inicio = time.perf_counter()
        with contextlib.redirect_stdout(io.StringIO()):
            caminho, custo = funcao()
            valido = validar_caminho(caminho, nomes_pontos, indice_inicio, indice_fim)
        segundos = time.perf_counter() - inicio
        resultados.append((nome_heuristica, custo, segundos, valido))

    executar("Vizinho", lambda: rota_vizinho_mais_proximo(
        matriz, nomes_pontos, indice_inicio, indice_fim))

    executar("CI", lambda: rota_aresta_mais_baratas(
        matriz, nomes_pontos, indice_inicio, indice_fim))

    def ci_2opt():
        caminho, _ = rota_aresta_mais_baratas(matriz, nomes_pontos, indice_inicio, indice_fim)
        return rota_2opt(matriz, caminho, nomes_pontos)
    executar("CI + 2-opt", ci_2opt)

    def ag_2opt():
        caminho, _ = rota_algoritmo_genetico(matriz, nomes_pontos, indice_inicio, indice_fim, semente=semente)
        return rota_2opt(matriz, caminho, nomes_pontos)
    executar("AG + 2opt", ag_2opt)
    
    return resultados

def main(instancias = INSTANCIAS, semente = SEMENTE_PADRAO):
    print(f"Semente: {semente}\n")
    print(f"{'instancia' :10} {'n' :>4} {'início' :6} {'fim' :>4} {'heurística' :12}"
          f"{'custo' :>10} {'tempo' :>9} {'válido' :>6} {'ótimo ciclo' :>12}")

    for nome, otimo in instancias.items():
        nomes_pontos, matriz = ler_instancia_atsp(f"{PASTA_INSTANCIAS}/{nome}.atsp")
        indice_inicio, indice_fim = escolher_extremos(len(nomes_pontos), semente)
        resultados = rodar_heuristicas(nomes_pontos, matriz, indice_inicio, indice_fim, semente)

        for heuristica, custo, segundos, valido in resultados:
            print(f"{nome:10} {len(nomes_pontos):>4} {indice_inicio:>6} {indice_fim:>4} "
                  f"{heuristica:12} {custo:>10} {segundos:>8.3f}s {str(valido):>6} {otimo:>12}")
        print()

if __name__ == "__main__":
    main()
