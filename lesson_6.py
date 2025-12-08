def is_edge(adj_matrix, a, b):
    if adj_matrix[a][b] == 1:
        return 1
    return -1

adj_matrix = [
    [0, 1, 0, 1],  # Вершина A
    [1, 0, 1, 0],  # Вершина B
    [0, 1, 0, 1],  # Вершина C
    [1, 0, 1, 0]   # Вершина D
]
print(is_edge(adj_matrix, 0, 0))