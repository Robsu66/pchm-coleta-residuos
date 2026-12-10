def calcular_custo_total(matriz, caminho):
    custo = 0
    for i in range(len(caminho) - 1):
        custo += matriz[caminho[i]][caminho[i + 1]]
    return custo


def validar_caminho(caminho, nomes_pontos, indice_garagem, indice_lixao):
    total_pontos = len(nomes_pontos)  # Quantidade de pontos que a rota precisa cobrir

    if len(caminho) != total_pontos:  # A rota precisa visitar todos os pontos, um por posição
        print(f"Caminho inválido: possui {len(caminho)} pontos, esperado {total_pontos}.")
        return False

    if caminho[0] != indice_garagem:  # A rota sempre começa na Garagem
        print(f"Caminho inválido: começa em '{nomes_pontos[caminho[0]]}', esperado 'Garagem'.")
        return False

    if caminho[-1] != indice_lixao:  # A rota sempre termina no Lixão
        print(f"Caminho inválido: termina em '{nomes_pontos[caminho[-1]]}', esperado 'Lixão'.")
        return False

    if sorted(caminho) != list(range(total_pontos)):  # Cada ponto precisa aparecer exatamente uma vez
        print("Caminho inválido: não passa por todos os pontos exatamente uma vez (há repetição ou ausência).")
        return False

    print("Caminho válido.")
    return True
