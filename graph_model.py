import networkx as nx
import random

def create_weighted_random_graph(number_of_vertices=20, minimum_number_of_edges=30):
    """
    Cria um grafo aleatório com um número especificado de vértices e um mínimo de arestas.
    As arestas são atribuídas com pesos aleatórios.
    """
    graph_object = nx.Graph()

    # Adiciona vértices ao grafo
    for vertex_id in range(number_of_vertices):
        graph_object.add_node(vertex_id)

    # Adiciona arestas aleatórias com pesos, garantindo o número mínimo de arestas
    while graph_object.number_of_edges() < minimum_number_of_edges:
        source_vertex = random.randint(0, number_of_vertices - 1)
        destination_vertex = random.randint(0, number_of_vertices - 1)
        # Garante que não haja loops (source_vertex != destination_vertex) e que a aresta não exista para evitar duplicatas
        if source_vertex != destination_vertex and not graph_object.has_edge(source_vertex, destination_vertex):
            edge_weight = random.randint(1, 10)  # Pesos aleatórios entre 1 e 10
            graph_object.add_edge(source_vertex, destination_vertex, weight=edge_weight)

    return graph_object

def find_shortest_path_using_dijkstra(graph_object, start_node, end_node):
    """
    Encontra o caminho mais curto entre dois nós em um grafo usando o algoritmo de Dijkstra.
    Retorna o caminho e o comprimento do caminho.
    """
    try:
        # Usa a função dijkstra_path do NetworkX para encontrar o caminho
        shortest_path = nx.dijkstra_path(graph_object, start_node, end_node, weight=\'weight\')
        # Usa a função dijkstra_path_length do NetworkX para encontrar o comprimento do caminho
        path_length = nx.dijkstra_path_length(graph_object, start_node, end_node, weight=\'weight\')
        return shortest_path, path_length
    except nx.NetworkXNoPath:
        # Retorna None e infinito se não houver caminho entre os nós
        return None, float(\'inf\')

if __name__ == \'__main__\':
    # Cria um grafo aleatório para demonstração
    demonstration_graph = create_weighted_random_graph()
    print(f"Número de vértices: {demonstration_graph.number_of_nodes()}")
    print(f"Número de arestas: {demonstration_graph.number_of_edges()}")
    print("Arestas e pesos:")
    for source_node_edge, destination_node_edge, edge_data in demonstration_graph.edges(data=True):
        print(f"({source_node_edge}, {destination_node_edge}, peso={edge_data[\'weight\']})")

    # --- Casos de Teste para o Algoritmo de Dijkstra ---

    # Caso de Teste 1: Caminho entre dois nós conectados
    start_node_test_1 = 0
    end_node_test_1 = 19
    print(f"\n--- Teste 1: Caminho de {start_node_test_1} para {end_node_test_1} ---")
    path_result_1, length_result_1 = find_shortest_path_using_dijkstra(demonstration_graph, start_node_test_1, end_node_test_1)
    if path_result_1:
        print(f"Caminho mais curto: {path_result_1}")
        print(f"Comprimento do caminho: {length_result_1}")
    else:
        print(f"Não há caminho de {start_node_test_1} para {end_node_test_1}.")

    # Caso de Teste 2: Caminho entre nós próximos (se existirem)
    # Tenta encontrar dois nós que estejam próximos no grafo gerado
    all_nodes_in_graph = list(demonstration_graph.nodes())
    if len(all_nodes_in_graph) >= 2:
        start_node_test_2 = all_nodes_in_graph[0]
        end_node_test_2 = all_nodes_in_graph[1]
        print(f"\n--- Teste 2: Caminho de {start_node_test_2} para {end_node_test_2} ---")
        path_result_2, length_result_2 = find_shortest_path_using_dijkstra(demonstration_graph, start_node_test_2, end_node_test_2)
        if path_result_2:
            print(f"Caminho mais curto: {path_result_2}")
            print(f"Comprimento do caminho: {length_result_2}")
        else:
            print(f"Não há caminho de {start_node_test_2} para {end_node_test_2}.")

    # Caso de Teste 3: Caminho para um nó inexistente (deve retornar erro ou None)
    # NetworkX lida com isso levantando um NetworkXPointlessConcept
    # start_node_test_3 = 0
    # end_node_test_3 = 99 # Nó que não existe
    # print(f"\n--- Teste 3: Caminho de {start_node_test_3} para {end_node_test_3} (nó inexistente) ---")
    # try:
    #     path_result_3, length_result_3 = find_shortest_path_using_dijkstra(demonstration_graph, start_node_test_3, end_node_test_3)
    #     if path_result_3:
    #         print(f"Caminho mais curto: {path_result_3}")
    #         print(f"Comprimento do caminho: {length_result_3}")
    #     else:
    #         print(f"Não há caminho de {start_node_test_3} para {end_node_test_3}.")
    # except nx.NetworkXError as e:
    #     print(f"Erro esperado: {e}")

    # Caso de Teste 4: Caminho em um grafo desconectado (se o grafo gerado for desconectado)
    # Para simular um grafo desconectado, poderíamos criar um grafo separado e tentar encontrar um caminho entre eles.
    # No entanto, com a geração aleatória atual, é provável que o grafo seja conectado.
    # Se o grafo gerado for desconectado, o Teste 1 ou 2 pode já demonstrar a ausência de caminho.
    # Vamos tentar um par de nós aleatórios que podem não ter um caminho direto ou indireto.
    start_node_test_4 = random.randint(0, demonstration_graph.number_of_nodes() - 1)
    end_node_test_4 = random.randint(0, demonstration_graph.number_of_nodes() - 1)
    while start_node_test_4 == end_node_test_4:
        end_node_test_4 = random.randint(0, demonstration_graph.number_of_nodes() - 1)

    print(f"\n--- Teste 4: Caminho de {start_node_test_4} para {end_node_test_4} (nós aleatórios) ---")
    path_result_4, length_result_4 = find_shortest_path_using_dijkstra(demonstration_graph, start_node_test_4, end_node_test_4)
    if path_result_4:
        print(f"Caminho mais curto: {path_result_4}")
        print(f"Comprimento do caminho: {length_result_4}")
    else:
        print(f"Não há caminho de {start_node_test_4} para {end_node_test_4}.")


