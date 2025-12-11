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
# print(is_edge(adj_matrix, 0, 0))



# ****************************** DFS **********************************
# Рекурсивна реалізація:
def dfs_recursive(graph, vertex, visited=None):
    if visited is None:
        visited = set()
    visited.add(vertex)
    print(vertex, end=' ')  # Відвідуємо вершину
    for neighbor in graph[vertex]:
        if neighbor not in visited:
            dfs_recursive(graph, neighbor, visited)

# Представлення графа за допомогою списку суміжності
graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}

# Виклик функції DFS
# dfs_recursive(graph, 'A')
# print(" ")


# Ітеративна реалізація:
def dfs_iterative(graph, start_vertex):
    visited = set()
    # Використовуємо стек для зберігання вершин
    stack = [start_vertex]  
    while stack:
        # Вилучаємо вершину зі стеку
        vertex = stack.pop()  
        if vertex not in visited:
            print(vertex, end=' ')
            # Відвідуємо вершину
            visited.add(vertex)
            # Додаємо сусідні вершини до стеку
            stack.extend(reversed(graph[vertex]))  

# Представлення графа за допомогою списку суміжності
graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}

# Виклик функції DFS
# dfs_iterative(graph, 'A')
# print(" ")




# **************************** BFS **************************
# Рекурсивна реалізація:
from collections import deque

def bfs_recursive(graph, queue, visited=None):
    # Перевіряємо, чи існує множина відвіданих вершин, якщо ні, то ініціалізуємо нову
    if visited is None:
        visited = set()
    # Якщо черга порожня, завершуємо рекурсію
    if not queue:
        return
    # Вилучаємо вершину з початку черги
    vertex = queue.popleft()
    # Перевіряємо, чи відвідували раніше дану вершину
    if vertex not in visited:
        # Якщо не відвідували, друкуємо вершину
        print(vertex, end=" ")
        # Додаємо вершину до множини відвіданих вершин.
        visited.add(vertex)
        # Додаємо невідвіданих сусідів даної вершини в кінець черги.
        queue.extend(set(graph[vertex]) - visited)
    # Рекурсивний виклик функції з тією ж чергою та множиною відвіданих вершин
    bfs_recursive(graph, queue, visited)

# Представлення графа за допомогою списку суміжності
graph = {
    "A": ["B", "C"],
    "B": ["A", "D", "E"],
    "C": ["A", "F"],
    "D": ["B"],
    "E": ["B", "F"],
    "F": ["C", "E"],
}

# Запуск рекурсивного алгоритму BFS
# bfs_recursive(graph, deque(["A"]))
# print(" ")



# Ітеративна реалізація:
from collections import deque

def bfs_iterative(graph, start):
    # Ініціалізація порожньої множини для зберігання відвіданих вершин
    visited = set()
    # Ініціалізація черги з початковою вершиною
    queue = deque([start])

    while queue:  # Поки черга не порожня, продовжуємо обхід
        # Вилучаємо першу вершину з черги
        vertex = queue.popleft()
        # Перевіряємо, чи була вершина відвідана раніше
        if vertex not in visited:
            # Якщо не була відвідана, друкуємо її
            print(vertex, end=" ")
            # Додаємо вершину до множини відвіданих вершин
            visited.add(vertex)
            # Додаємо всіх невідвіданих сусідів вершини до кінця черги
            # Операція різниці множин вилучає вже відвідані вершини зі списку сусідів
            queue.extend(set(graph[vertex]) - visited)
    # Повертаємо множину відвіданих вершин після завершення обходу
    return visited  

# Представлення графа за допомогою списку суміжності
graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}

# Запуск алгоритму BFS
# bfs_iterative(graph, 'A')
# print(" ")



import networkx as nx

# Створення графа
G = nx.Graph()

# Додавання міст і доріг
G.add_edge('A', 'B', weight=5)
G.add_edge('A', 'C', weight=10)
G.add_edge('B', 'D', weight=3)
G.add_edge('C', 'D', weight=2)
G.add_edge('D', 'E', weight=4)

# Застосування алгоритму Дейкстри
shortest_paths = nx.single_source_dijkstra_path(G, source='A')
shortest_path_lengths = nx.single_source_dijkstra_path_length(G, source='A')

# print(shortest_paths)  # виведе найкоротші шляхи від вузла 'A' до всіх інших вузлів
# print(shortest_path_lengths)  # виведе довжини найкоротших шляхів від вузла 'A' до всіх інших вузлів




# *************************** PageRank ******************************
import networkx as nx
# Створення графа
G = nx.DiGraph()  # Створення спрямованого графа

# Додавання вершин та ребер до графа
edges = [("A", "B"), ("A", "C"), ("B", "C"), ("B", "A"), ("C", "A"), ("D", "C"), ("C", "D")]
G.add_edges_from(edges)

# Застосування алгоритму PageRank
pagerank = nx.pagerank(G, alpha=0.85)  # alpha - це фактор згладжування

# Виведення результатів PageRank
for node, rank in pagerank.items():
    print(f'{node}: {rank}')

# Візуалізація графа:
import matplotlib.pyplot as plt

plt.figure(figsize=(6, 6))
nx.draw_networkx(G, with_labels=True)
plt.show()
