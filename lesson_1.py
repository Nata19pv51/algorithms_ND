# def dot_product(v1, v2):
#     return sum(x*y for x, y in zip(v1, v2))


# def get_orthogonal_pairs(vectors):
#     n = len(vectors)
#     orthogonal_pairs = []
#     for i in range(n):
#         for j in range(i+1, n):
#             if dot_product(vectors[i], vectors[j]) == 0:
#                 orthogonal_pairs.append((i, j))
    
#     return orthogonal_pairs

# vectors = [[1, 0, 0], [0, 1, 0], [0, 0, 1], [1, 1, 1]]
# print(get_orthogonal_pairs(vectors))



def multiply_matrices(A, B):
    n = len(A)  # n — розмірність матриці (тобто кількість рядків або стовпців)
    C = [[0 for _ in range(n)] for _ in range(n)]

    # У цьому коді ми маємо три вкладені цикли, кожен з яких проходить від 0 до n:

    for i in range(n):
        for j in range(n):
            for k in range(n):
                C[i][j] += A[i][k] * B[k][j]

    return C

# A = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
# B = [[10, 11, 12], [13, 14, 15], [16, 17, 18]]

# print(multiply_matrices(A, B))



# Просторова складність O(n2). 
# Алгоритм використовує обсяг пам'яті, 
# пропорційний квадрату розміру вхідних даних. 
# Це часто трапляється при роботі з масивами, що створюються динамічно. 
# Наприклад, створення списку всіх пар елементів:
def generate_pairs(items):
    return [(items[i], items[j]) for i in range(len(items)) for j in range(i+1, len(items))]


# Просторова складність O(1). 
# Алгоритм використовує сталий обсяг пам'яті, 
# незалежно від розміру вхідних даних. 
# Наприклад, отримання елемента з масиву за індексом:
def get_item_by_index(items, index):
    return items[index]


# Просторова складність O(n). 
# Алгоритм використовує обсяг пам'яті, пропорційний розміру вхідних даних. 
# Це найчастіше трапляється, коли ми створюємо копію вхідних даних або зберігаємо проміжні результати. 
# Наприклад операція обернення списку:
def reverse_list(items):
    return items[::-1]

# items = [1, 2, 3, 4]
# print(generate_pairs(items))
# print(get_item_by_index(items, 2))
# print(reverse_list(items))


# Fibonacci - замість рекурсивного підходу, де деякі обчислення можуть відбуватися кілька разів, 
# ми можемо зберігати раніше обчислені значення для ефективного визначення наступних чисел у послідовності.
def fibonacci(n):
    fib = [0, 1] + [0]*(n-1)
    for i in range(2, n+1):
        fib[i] = fib[i-1] + fib[i-2]
    return fib[n]

# print(fibonacci(10))    # Output: 55





import time
import random
def quicksort(arr):
    if len(arr) <= 1:
        return arr

    pivot = arr[len(arr)//2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quicksort(left) + middle + quicksort(right)

def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]

# Benchmark
arr = [random.randint(1,1000) for _ in range(10000)]
start = time.time()
quicksort(arr.copy())
print(f"Quicksort: {time.time()-start:.4f}s")
start = time.time()
bubble_sort(arr.copy())
print(f"Bubble Sort: {time.time()-start:.4f}s")
