import networkx as nx

G = nx.Graph()

G.add_node("A")
G.add_nodes_from(["B", "C", "D"])

G.add_edge("A", "B")
G.add_edges_from([("A", "C"), ("B", "C"), ("B", "D")])

print(G.nodes())  # ['A', 'B', 'C', 'D']
print(G.edges())  # [('A', 'B'), ('A', 'C'), ('B', 'C'), ('B', 'D')]
print(list(G.neighbors("A")))  # ['B', 'C']

# G.remove_node("A")
# G.remove_nodes_from(["B", "C"])
# G.remove_edge("A", "B")
G.remove_edges_from([("A", "C"), ("B", "D")])

print(G.edges())

print("***************************************************")
# створення орієнтованого графа:
DG = nx.DiGraph()
# Ребра додаються так само, як і в неорієнтованому графі, 
# але вони будуть мати напрямок:
DG.add_edge("A", "B")
DG.add_edge("B", "A")

print("***************************************************")
# створегння орієнтованого графа на його основі неорієнтованого:
G = nx.Graph()
G.add_edges_from([("A", "B"), ("B", "C")])
DG = nx.DiGraph(G)

print("***************************************************")
# Вузли можуть бути числами, рядками, зображеннями, 
# XML об'єктами, іншими графами тощо:
G.add_node(1)
G.add_node("A")
G.add_node((2, 3))

# ребра можуть мати додаткові атрибути, такі як вага, етикетка тощо
G.add_edge(1, "A", weight=2.5, label="connection")

# атрибути до вузлів і ребер під час їх створення або після:
G.nodes[1]["color"] = "red"
G.edges[1, "A"]["label"] = "bridge"

neighbors_of_A = G["A"] # {'B': {}, 'C': {}}
print(neighbors_of_A)

# Щоб дізнатися, які вузли з'єднані з конкретним вузлом, 
# використовують індексацію графа за допомогою імені вузла:
edge_info = G["A"]["B"]  # {}

# Щоб отримати інформацію про ребро між двома вузлами, 
# використовуйте подвійну індексацію:
edge_info = G["A"]["B"]
print(edge_info)
# edge_weight = G["A"]["B"]["weight"]
# print(edge_weight)

# 1. Використання .get() для безпечного доступу (поверне None або дефолтне значення, якщо ключ відсутній)
edge_attributes = G["A"]["B"]
edge_weight = edge_attributes.get("weight", "Вага не задана") 
print(f"Вага: {edge_weight}")

# 2. Перевірка наявності ключа перед доступом
if "weight" in G["A"]["B"]:
    edge_weight = G["A"]["B"]["weight"]
else:
    print("Ребро не має атрибута 'weight'.")

# додати атрибут до графа:   
G.graph["name"] = "My Graph"

# додати атрибут до конкретного вузла:
G.nodes["A"]["color"] = "blue"

# додати атрибут до ребра:
G["A"]["B"]["weight"] = 5

#  можна додавати атрибути під час створення вузлів і ребер:
G.add_node("A", color="red")
G.add_edge("A", "B", weight=4)


print("***************************************************")
import networkx as nx
import matplotlib.pyplot as plt

G = nx.Graph()

G.add_node("A")
G.add_nodes_from(["B", "C", "D"])

G.add_edge("A", "B")
G.add_edges_from([("A", "C"), ("B", "C"), ("B", "D")])

num_nodes = G.number_of_nodes()  # 4
num_edges = G.number_of_edges()  # 4
is_connected = nx.is_connected(G)
print(is_connected)


print("***************************************************")
# ступінь центральності - кількість з'єднань, які має вузол:
degree_centrality = nx.degree_centrality(G)  # {'A': 0.6666666666666666, 'B': 1.0, 'C': 0.6666666666666666, 'D': 0.3333333333333333}

#  близькість - обернене значення середньої відстані від вузла до всіх інших вузлів у графі:
closeness_centrality = nx.closeness_centrality(G)  # {'A': 0.75, 'B': 1.0, 'C': 0.75, 'D': 0.6}

# посередництво - кількість найкоротших шляхів між усіма парами вузлів, які проходять через даний вузол:
betweenness_centrality = nx.betweenness_centrality(G)  # {'A': 0.0, 'B': 0.6666666666666666, 'C': 0.0, 'D': 0.0}

# найкоротший шлях між двома вузлами:
path = nx.shortest_path(G, source="A", target="D")  # ['A', 'B', 'D']

# середня довжина шляху у графі:
avg_path_length = nx.average_shortest_path_length(G)  # 1.3333333333333333


print("***************************************************")
# малюєм граф:
# import matplotlib.pyplot as plt
# G = nx.complete_graph(8)
# nx.draw(G, with_labels=True)
# plt.show()

# networkx.draw(G, pos=None, ax=None, **kwds)
# необов'язкових ключових параметрів **kwds:
# with_labels — логічне значення, яке вказує, чи слід відображати мітки вершин (за замовчуванням True).
# font_weight — вага шрифту для міток вершин ('normal')
# node_color — колір вершин ('blue')
# edge_color — колір ребер ('black')
# node_size — розмір вершин (300)

G = nx.complete_graph(4)
options = {
    "node_color": "yellow",
    "edge_color": "lightblue",
    "node_size": 500,
    "width": 3,
    "with_labels": True
}
# nx.draw(G, **options)
# plt.show()



# Кругова розкладка (circular_layout):
G = nx.complete_graph(8)
pos = nx.circular_layout(G)
# nx.draw(G, pos, with_labels=True)
# plt.title("Circular Layout")
# plt.show()


# Випадкова розкладка (random_layout):
G = nx.complete_graph(8)
pos = nx.random_layout(G)
# nx.draw(G, pos, with_labels=True)
# plt.title("Random Layout")
# plt.show()


# Камеральна розкладка (shell_layout):
G = nx.complete_graph(8)
pos = [[0, 1, 2], [3, 4], [5, 6, 7]]  # Вказує камери для розташування вершин
pos = nx.shell_layout(G, pos)
# nx.draw(G, pos, with_labels=True)
# plt.title("Shell Layout")
# plt.show()



# Створення орієнтованого графа
G = nx.DiGraph()
# Додавання ребер
G.add_edges_from([(1, 2), (2, 3), (3, 4), (4, 3), (4, 1)])
# Малювання графа
pos = nx.spring_layout(G)
# nx.draw(G, pos, with_labels=True, arrows=True)
# plt.show()



# Реалізація обходу графа в глибину (DFS) і ширину (BFS):
# Створення графа
graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}

G = nx.Graph(graph)
# DFS
dfs_tree = nx.dfs_tree(G, source='A')
print(list(dfs_tree.edges()))  # виведе ребра DFS-дерева з коренем у вузлі A
# BFS
bfs_tree = nx.bfs_tree(G, source='A')
print(list(bfs_tree.edges()))  # виведе ребра BFS-дерева з коренем у вузлі A

