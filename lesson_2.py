import numpy as np

# ***************************** МАСИВИ (Arrays) *******************************
# це структури даних, що використовуються для зберігання однотипних елементів у пам'яті.
# Масиви являють собою суцільний блок пам'яті, який може бути поділений на 
# індивідуальні 'клітинки', кожна з яких зберігає елемент масиву.
arr1 = np.array([1, 2, 3, 4, 5])
arr2 = np.array([4, 6, 1, 4, 2])
# print(arr1)
# print(arr1 + 2)
# print(np.sum(arr1))
# print(np.max(arr1))
# print(np.min(arr1))
# print(np.mean(arr1))
# print(arr1 + arr2)
# print(arr1 * arr2)


arr = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
# print(arr)


# ************************** СПИСКИ (List) ************************************
my_list = [1, 5, 3, 4, 2]
# print(my_list)   # Output: [1, 5, 3, 4, 2]

my_list.append(6)
# print(my_list)

my_list.insert(3, 4)    # Insert number 4 at position 3
# print(my_list)

my_list.remove(4)   # Removes number 4 from the list
# print(my_list)

my_list.sort()
# print(my_list)

# *************************** Dictionaries ***********************************
my_dict = {'name': 'John', 'age': 25}
# print(my_dict)  # Output: {'name': 'John', 'age': 25}
# print(my_dict['name'])

my_dict['age'] = 26
# print(my_dict)

my_dict['city'] = 'New York'
# print(my_dict)

# The dict() constructor builds dictionaries directly from sequences of key-value pairs:
direct_dict = dict([('sape', 4139), ('guido', 4127), ('jack', 4098)])
# print(direct_dict)


# *********************************** SET ***************************************
my_set = set([1, 2, 3, 4, 5])
# print(my_set)   # Output: {1, 2, 3, 4, 5}

my_set.add(6)
# print(my_set)

my_set.remove(1)
# print(my_set)

set1 = {1, 2, 3, 4, 5}
set2 = {4, 5, 6, 7, 8}
# print(set1.union(set2)) # Output: {1, 2, 3, 4, 5, 6, 7, 8}
# print(set1.intersection(set2)) # Output: {4, 5}
# print(set1.difference(set2)) # Output: {1, 2, 3}
# print(set1.symmetric_difference(set2)) # Output: {1, 2, 3, 6, 7, 8}



# **************************** STACK **************************************
stack = []
stack.append('a')
stack.append('b')
stack.append('c')
stack.append('d')
stack.append('e')
# print(stack)

# print(stack.pop())
# print(stack)

# # Peek (або Top): Операція, яка повертає елемент на верхівці стеку без його видалення
# def peek(stack):
#   return stack[-1]
# print(peek(stack)) 

# # is_empty: Операція, яка перевіряє, чи стек порожній:
# def is_empty(stack):
#     return len(stack) == 0
# print(is_empty(stack))  # Output: False

class Stack:
    def __init__(self):
        self.stack = []

    # Додавання елемента до стеку
    def push(self, item):
        self.stack.append(item)

    # Видалення елемента зі стеку
    def pop(self):
        if len(self.stack) < 1:
            return None
        return self.stack.pop()

    # Перевірка, чи стек порожній
    def is_empty(self):
        return len(self.stack) == 0

    # Перегляд верхнього елемента стеку без його видалення
    def peek(self):
        if not self.is_empty():
            return self.stack[-1]

s = Stack()
s.push('a')
s.push('b')
s.push('c')
# print(s.peek()) # Output: 'c'
# print(s.pop())  # Output: 'c'
# print(s.peek()) # Output: 'b'
# print(s.is_empty()) # Output: False



# # ************************************** QUEUE ***********************************
# from queue import Queue

# # Створюємо чергу
# q = Queue()
# q1 = Queue(maxsize = 3)
# print(q1.empty())

# q1.put('a')
# q1.put('b')
# q1.put('c')
# print(f"q1 - full: {q1.full()}")

# # Додаємо елементи
# q.put('a')
# q.put('b')
# q.put('c')
# print(f"q - full {q.full()}")
# print(f"q size: {q.qsize()}")
# print(f"q1 size: {q1.qsize()}")
# # print(q.queue)  # Output: deque(['a', 'b', 'c'])

# # Видаляємо елемент
# q.get()
# # print(q.queue)  # Output: deque(['b', 'c'])



from queue import Queue
import random

class Client:
    def __init__(self, name):
        self.name = name
        self.operations = random.randint(1, 5)  # Випадкова кількість операцій

class Bank:
    def __init__(self):
        self.clients = Queue()

    def new_client(self, client):
        self.clients.put(client)

    def serve_clients(self):
        while not self.clients.empty():
            current_client = self.clients.get()
            print(f"Обслуговуємо клієнта {current_client.name} з {current_client.operations} операцій")
            # Тут можна додати час обслуговування та іншу логіку

# # Створюємо банк
# bank = Bank()

# # Додаємо клієнтів
# for i in range(5):
#     bank.new_client(Client(f"Client-{i}"))

# # Обслуговуємо клієнтів
# bank.serve_clients()



# ******************************* DEQUE **************************************
# from collections import deque

# d = deque()
# print(d)  # deque([])

# # Додавання елементів:
# d.append('right')
# d.appendleft('left')
# print(d)  # deque(['left', 'right'])

# # Видалення елементів:
# d.pop()
# d.popleft()
# print(d)  # deque([])

# # Розширення двосторонньої черги:
# d.extend(['a', 'b', 'c'])
# d.extendleft(['x', 'y', 'z'])
# print(d)  # deque(['z', 'y', 'x', 'a', 'b', 'c'])

# d.rotate(1)
# print(d)
# d.rotate(2)
# print(d)

# d.rotate(-1)
# print(d)
# d.rotate(-2)
# print(d)


# #Обмеження розміру:
# d = deque(maxlen=3)
# d.extend([1, 2, 3])
# print(d)  # deque([1, 2, 3])
# d.append(4)
# print(d)  # deque([2, 3, 4])

# #Показуєм скільки разів зустрічається елемент в deque:
# d = deque([1, 2, 3, 4, 2, 5])
# print(d)
# print(d.count(4))  # 4 зустрічається 1 раз
# print(d.count(2)) # 2 зустрічається 2 рази



# ********************************** Linked Lists ********************************
class Node:
    def __init__(self, data=None):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def insert_at_end(self, data):
        if not self.head:
            self.head = Node(data)
        else:
            cur = self.head
            while cur.next:
                cur = cur.next
            cur.next = Node(data)

    def insert_at_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def insert_after(self, prev_node: Node, data):
        if prev_node is None:
            print("Попереднього вузла не існує.")
            return
        new_node = Node(data)
        # перевизначаємо вказівник next  
        new_node.next = prev_node.next
        prev_node.next = new_node

    # def insert_before(self, next_node: Node, data):
    #     if next_node is None:
    #         print("Вказаний вузол не існує.")
    #         return
    #     new_node = Node(data)
    #     # перевизначаємо вказівник next  
    #     new_node.next = next_node
    #     prev_node.next = new_node

    def search_element(self, data) -> Node | None:
        cur = self.head
        while cur:
            if cur.data == data:
                return cur
            cur = cur.next
        return None

    def delete_node(self, key: int):
        cur = self.head
        if cur and cur.data == key:
            self.head = cur.next
            cur = None
            return
        prev = None
        while cur and cur.data != key:
            prev = cur
            cur = cur.next
        if cur is None:
            return
        prev.next = cur.next
        cur = None

    def print_list(self):
        current = self.head
        while current:
            print(current.data)
            current = current.next

# llist = LinkedList()

# # Вставляємо вузли в початок
# llist.insert_at_beginning(5)
# llist.insert_at_beginning(10)
# llist.insert_at_beginning(15)

# # Вставляємо вузли в кінець
# llist.insert_at_end(20)
# llist.insert_at_end(25)

# # Друк зв'язного списку
# print("Зв'язний список:")
# llist.print_list()

# # Видаляємо вузол
# llist.delete_node(10)

# print("\nЗв'язний список після видалення вузла з даними 10:")
# llist.print_list()

# # Пошук елемента у зв'язному списку
# print("\nШукаємо елемент 15:")
# element = llist.search_element(15)
# if element:
#   print(element.data)


# # ********************************* GRAPHS ****************************************
# import networkx as nx
# import matplotlib.pyplot as plt

# # Створюємо порожній граф
# G = nx.Graph()

# # Додаємо вершини
# G.add_node("A")
# G.add_node("B")
# G.add_node("C")

# # Додаємо з'єднання
# G.add_edge("A", "B")
# G.add_edge("B", "C")

# # Задаємо розташування вершин
# positions = {
#     "A": (0, 0.5),
#     "B": (1, 0.5),
#     "C": (2, 0.5)
# }

# # Малюємо граф
# plt.figure(figsize=(6,6))
# nx.draw_networkx(G, pos=positions, with_labels=True, font_weight='bold', node_color='lightblue', edge_color='gray')
# plt.axis("off")
# plt.show()




arr = np.array([1, 2, 3])
print(arr.dtype)
print(arr)

arr.dtype = np.int8
print(arr)

# arr[1] = 2
arr[3] = 4
arr[4] = 4
print(arr)
print(arr.dtype)
arr.dtype = np.int64
print(arr)

# print("******************** arr2 *******************")
# arr2 = np.array([1,2,3,4])
# arr2[4] = 4
# print(arr2)
# arr2.dtype = np.int8
# print(arr2)
# arr2.dtype = np.int64
# print(arr2)

# # arr2[2] = 4
# # print(arr2)