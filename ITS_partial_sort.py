import random

def create_value_blocks(arr, num_blocks):
    min_val = min(arr)
    max_val = max(arr)
    range_val = max_val - min_val + 1
    
    block_size = range_val / num_blocks
    
    # Межі блоків: [(min1, max1), (min2, max2), ...]
    boundaries = []
    for i in range(num_blocks):
        low = min_val + i * block_size
        high = min_val + (i + 1) * block_size - 1
        boundaries.append((low, high))
    # Останній блок включає максимум
    boundaries[-1] = (boundaries[-1][0], max_val)

    # Переставляємо елементи по блоках за значенням
    blocks = [[] for _ in range(num_blocks)]
    for val in arr:
        # Знаходимо блок для val
        for i, (low, high) in enumerate(boundaries):
            if low <= val <= high:
                blocks[i].append(val)
                break

    # Знаходимо реальні мін і макс кожного блоку
    index = []
    for i, block in enumerate(blocks):
        if block:
            block_min = min(block)
            block_max = max(block)
        else:
            block_min = None
            block_max = None
        index.append({
            "block_num": i,
            "min": block_min,
            "max": block_max
        })
    return blocks, index

def search_indexed_value_blocks(blocks, index, target):
    # Знаходимо блок, куди може потрапити target
    candidate_block_num = None
    for info in index:
        if info["min"] is not None and info["min"] <= target <= info["max"]:
            candidate_block_num = info["block_num"]
            break
    if candidate_block_num is None:
        return -1, None

    # Лінійний пошук у блоці
    for i, val in enumerate(blocks[candidate_block_num]):
        if val == target:
            return i, candidate_block_num
    # from a_linear_search import linear_search
    # return linear_search(blocks[candidate_block_num], target)
    return -1, None

if __name__ == "__main__":
    # Приклад випадкового масиву
    arr = [random.randint(0, 99) for _ in range(50)]
    print("Початковий масив:")
    print(arr)

    num_blocks = 5
    blocks, index = create_value_blocks(arr, num_blocks)

    print("\nІндексна таблиця (блоки за значеннями):")
    for info in index:
        print(f"Блок {info['block_num']}: діапазон [{info['min']}, {info['max']}]")

    for i, block in enumerate(blocks):
        print(f"Блок {i} елементи: {block}")

    target = int(input("\nВведіть число для пошуку: "))
    pos, block_num = search_indexed_value_blocks(blocks, index, target)
    if pos != -1:
        print(f"Знайдено число {target} у блоці {block_num}, позиція у блоці {pos}")
    else:
        print(f"Число {target} не знайдено.")