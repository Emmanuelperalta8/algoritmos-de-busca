"""
Implementação dos Algoritmos de Busca:
- BFS (Busca em Largura)
- DFS (Busca em Profundidade)
- Dijkstra
- A* (A-estrela)

Problema: Mapa de cidades brasileiras com distâncias (grafo ponderado)
"""

import heapq
from collections import deque

# ============================================================
# DEFINIÇÃO DO GRAFO - Mapa de Cidades Brasileiras
# ============================================================
# Grafo não-ponderado (para BFS e DFS)
grafo_nao_ponderado = {
    'Brasília':    ['Goiânia', 'Belo Horizonte', 'Salvador'],
    'Goiânia':     ['Brasília', 'Cuiabá', 'Campo Grande'],
    'Belo Horizonte': ['Brasília', 'São Paulo', 'Rio de Janeiro'],
    'Salvador':    ['Brasília', 'Recife', 'Fortaleza'],
    'São Paulo':   ['Belo Horizonte', 'Rio de Janeiro', 'Curitiba'],
    'Rio de Janeiro': ['São Paulo', 'Belo Horizonte'],
    'Curitiba':    ['São Paulo', 'Florianópolis', 'Porto Alegre'],
    'Florianópolis': ['Curitiba', 'Porto Alegre'],
    'Porto Alegre':  ['Curitiba', 'Florianópolis'],
    'Recife':      ['Salvador', 'Fortaleza', 'Natal'],
    'Fortaleza':   ['Salvador', 'Recife', 'Natal'],
    'Natal':       ['Recife', 'Fortaleza'],
    'Cuiabá':      ['Goiânia', 'Campo Grande', 'Porto Velho'],
    'Campo Grande':['Goiânia', 'Cuiabá', 'Curitiba'],
    'Porto Velho': ['Cuiabá', 'Manaus'],
    'Manaus':      ['Porto Velho', 'Belém'],
    'Belém':       ['Manaus'],
}

# Grafo ponderado (distâncias em km, para Dijkstra e A*)
grafo_ponderado = {
    'Brasília':       [('Goiânia', 209), ('Belo Horizonte', 716), ('Salvador', 1441)],
    'Goiânia':        [('Brasília', 209), ('Cuiabá', 694), ('Campo Grande', 839)],
    'Belo Horizonte': [('Brasília', 716), ('São Paulo', 586), ('Rio de Janeiro', 434)],
    'Salvador':       [('Brasília', 1441), ('Recife', 839), ('Fortaleza', 1183)],
    'São Paulo':      [('Belo Horizonte', 586), ('Rio de Janeiro', 429), ('Curitiba', 408)],
    'Rio de Janeiro': [('São Paulo', 429), ('Belo Horizonte', 434)],
    'Curitiba':       [('São Paulo', 408), ('Florianópolis', 300), ('Campo Grande', 986)],
    'Florianópolis':  [('Curitiba', 300), ('Porto Alegre', 476)],
    'Porto Alegre':   [('Curitiba', 640), ('Florianópolis', 476)],
    'Recife':         [('Salvador', 839), ('Fortaleza', 800), ('Natal', 287)],
    'Fortaleza':      [('Salvador', 1183), ('Recife', 800), ('Natal', 537)],
    'Natal':          [('Recife', 287), ('Fortaleza', 537)],
    'Cuiabá':         [('Goiânia', 694), ('Campo Grande', 694), ('Porto Velho', 1457)],
    'Campo Grande':   [('Goiânia', 839), ('Cuiabá', 694), ('Curitiba', 986)],
    'Porto Velho':    [('Cuiabá', 1457), ('Manaus', 900)],
    'Manaus':         [('Porto Velho', 900), ('Belém', 1293)],
    'Belém':          [('Manaus', 1293)],
}

# Heurística para A* - distância em linha reta até Porto Alegre (destino)
heuristica_porto_alegre = {
    'Brasília':       1432,
    'Goiânia':        1546,
    'Belo Horizonte': 1077,
    'Salvador':       2218,
    'São Paulo':      712,
    'Rio de Janeiro': 1107,
    'Curitiba':       608,
    'Florianópolis':  476,
    'Porto Alegre':   0,
    'Recife':         3090,
    'Fortaleza':      3605,
    'Natal':          3340,
    'Cuiabá':         1950,
    'Campo Grande':   1372,
    'Porto Velho':    2800,
    'Manaus':         3400,
    'Belém':          3650,
}

# ============================================================
# 1. BFS - BUSCA EM LARGURA
# ============================================================
def bfs(grafo, inicio, destino):
    """
    Busca em Largura (Breadth-First Search).
    Explora todos os vizinhos antes de avançar para o próximo nível.
    Garantida para encontrar o caminho com MENOS ARESTAS.
    """
    if inicio == destino:
        return [inicio], 0

    visitados = {inicio}
    fila = deque([[inicio]])  # Fila de caminhos
    nos_expandidos = 0

    while fila:
        caminho = fila.popleft()
        no_atual = caminho[-1]
        nos_expandidos += 1

        for vizinho in grafo.get(no_atual, []):
            if vizinho not in visitados:
                novo_caminho = caminho + [vizinho]
                if vizinho == destino:
                    return novo_caminho, nos_expandidos
                visitados.add(vizinho)
                fila.append(novo_caminho)

    return None, nos_expandidos  # Sem solução


# ============================================================
# 2. DFS - BUSCA EM PROFUNDIDADE
# ============================================================
def dfs(grafo, inicio, destino):
    """
    Busca em Profundidade (Depth-First Search).
    Explora um ramo completo antes de tentar outro.
    Usa uma pilha (recursão ou pilha explícita).
    Pode não encontrar o caminho mais curto.
    """
    if inicio == destino:
        return [inicio], 0

    visitados = set()
    pilha = [[inicio]]  # Pilha de caminhos
    nos_expandidos = 0

    while pilha:
        caminho = pilha.pop()
        no_atual = caminho[-1]

        if no_atual in visitados:
            continue

        visitados.add(no_atual)
        nos_expandidos += 1

        if no_atual == destino:
            return caminho, nos_expandidos

        for vizinho in reversed(grafo.get(no_atual, [])):
            if vizinho not in visitados:
                pilha.append(caminho + [vizinho])

    return None, nos_expandidos  # Sem solução


# ============================================================
# 3. DIJKSTRA
# ============================================================
def dijkstra(grafo, inicio, destino):
    """
    Algoritmo de Dijkstra.
    Encontra o caminho de MENOR CUSTO em grafos ponderados
    com pesos não-negativos.
    Usa fila de prioridade (min-heap).
    """
    # (custo, nó_atual, caminho)
    heap = [(0, inicio, [inicio])]
    visitados = {}
    nos_expandidos = 0

    while heap:
        custo, no_atual, caminho = heapq.heappop(heap)

        if no_atual in visitados:
            continue

        visitados[no_atual] = custo
        nos_expandidos += 1

        if no_atual == destino:
            return caminho, custo, nos_expandidos

        for vizinho, peso in grafo.get(no_atual, []):
            if vizinho not in visitados:
                heapq.heappush(heap, (custo + peso, vizinho, caminho + [vizinho]))

    return None, float('inf'), nos_expandidos  # Sem solução


# ============================================================
# 4. A* (A-ESTRELA)
# ============================================================
def a_estrela(grafo, inicio, destino, heuristica):
    """
    Algoritmo A* (A-estrela).
    Combina custo real g(n) com estimativa heurística h(n).
    f(n) = g(n) + h(n)
    Garantido ótimo quando a heurística é admissível (nunca superestima).
    """
    # (f, g, nó_atual, caminho)
    heap = [(heuristica[inicio], 0, inicio, [inicio])]
    visitados = {}
    nos_expandidos = 0

    while heap:
        f, g, no_atual, caminho = heapq.heappop(heap)

        if no_atual in visitados:
            continue

        visitados[no_atual] = g
        nos_expandidos += 1

        if no_atual == destino:
            return caminho, g, nos_expandidos

        for vizinho, peso in grafo.get(no_atual, []):
            if vizinho not in visitados:
                novo_g = g + peso
                novo_f = novo_g + heuristica.get(vizinho, 0)
                heapq.heappush(heap, (novo_f, novo_g, vizinho, caminho + [vizinho]))

    return None, float('inf'), nos_expandidos  # Sem solução


# ============================================================
# EXECUÇÃO E RESULTADOS
# ============================================================
def imprimir_separador(titulo):
    print("\n" + "="*60)
    print(f"  {titulo}")
    print("="*60)

def imprimir_resultado_bfs_dfs(algoritmo, caminho, nos_expandidos):
    if caminho:
        print(f"  Caminho encontrado: {' -> '.join(caminho)}")
        print(f"  Arestas percorridas: {len(caminho) - 1}")
        print(f"  Nós expandidos: {nos_expandidos}")
    else:
        print("  Nenhum caminho encontrado.")

def imprimir_resultado_ponderado(algoritmo, caminho, custo, nos_expandidos):
    if caminho:
        print(f"  Caminho encontrado: {' -> '.join(caminho)}")
        print(f"  Custo total: {custo} km")
        print(f"  Cidades visitadas: {len(caminho)}")
        print(f"  Nós expandidos: {nos_expandidos}")
    else:
        print("  Nenhum caminho encontrado.")


if __name__ == "__main__":
    ORIGEM  = 'Manaus'
    DESTINO = 'Porto Alegre'

    print("\n" + "#"*60)
    print("#  ALGORITMOS DE BUSCA EM GRAFOS")
    print("#  Problema: Rota entre Cidades Brasileiras")
    print(f"#  Origem:  {ORIGEM}")
    print(f"#  Destino: {DESTINO}")
    print("#"*60)

    # BFS
    imprimir_separador("BFS - Busca em Largura")
    caminho, nos = bfs(grafo_nao_ponderado, ORIGEM, DESTINO)
    imprimir_resultado_bfs_dfs("BFS", caminho, nos)

    # DFS
    imprimir_separador("DFS - Busca em Profundidade")
    caminho, nos = dfs(grafo_nao_ponderado, ORIGEM, DESTINO)
    imprimir_resultado_bfs_dfs("DFS", caminho, nos)

    # Dijkstra
    imprimir_separador("Dijkstra")
    caminho, custo, nos = dijkstra(grafo_ponderado, ORIGEM, DESTINO)
    imprimir_resultado_ponderado("Dijkstra", caminho, custo, nos)

    # A*
    imprimir_separador("A* (A-estrela)")
    caminho, custo, nos = a_estrela(grafo_ponderado, ORIGEM, DESTINO, heuristica_porto_alegre)
    imprimir_resultado_ponderado("A*", caminho, custo, nos)

    # Comparação adicional com rotas diferentes
    print("\n\n" + "#"*60)
    print("#  COMPARAÇÃO: Brasília -> Porto Alegre")
    print("#"*60)

    O2, D2 = 'Brasília', 'Porto Alegre'

    imprimir_separador("BFS")
    caminho, nos = bfs(grafo_nao_ponderado, O2, D2)
    imprimir_resultado_bfs_dfs("BFS", caminho, nos)

    imprimir_separador("DFS")
    caminho, nos = dfs(grafo_nao_ponderado, O2, D2)
    imprimir_resultado_bfs_dfs("DFS", caminho, nos)

    imprimir_separador("Dijkstra")
    caminho, custo, nos = dijkstra(grafo_ponderado, O2, D2)
    imprimir_resultado_ponderado("Dijkstra", caminho, custo, nos)

    imprimir_separador("A*")
    caminho, custo, nos = a_estrela(grafo_ponderado, O2, D2, heuristica_porto_alegre)
    imprimir_resultado_ponderado("A*", caminho, custo, nos)

    print("\n")
