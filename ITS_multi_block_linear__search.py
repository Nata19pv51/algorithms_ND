import random
import time

def split_array_to_index_blocks(arr, block_size):
    """Розбиває масив на послідовні блоки по block_size елементів"""
    blocks = [arr[i:i+block_size] for i in range(0, len(arr), block_size)]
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



def search_in_blocks_unordered(blocks, index, target):
    print(f"Пошук числа {target} у блоках, розбитих за індексами...")
    candidate_blocks = []
    for info in index:
        # Шукаємо у блоках, де target може бути за діапазоном значень
        if info["min"] is not None and info["min"] <= target <= info["max"]:
            candidate_blocks.append(info["block_num"])

    if not candidate_blocks:
        print("Число не входить до діапазону жодного блоку.")
        return -1, None, None

    print(f"Пошук у блоках: {candidate_blocks}")

    # Імітуємо паралельний пошук по блоках (крок за кроком)
    max_len = max(len(blocks[b]) for b in candidate_blocks)
    for step in range(max_len):
        for b in candidate_blocks:
            if step < len(blocks[b]):
                print(f"Перевірка блоку {b}, індекс {step}, значення: {blocks[b][step]}")
                if blocks[b][step] == target:
                    print(f"Знайдено {target} у блоці {b}, позиція {step}")
                    return step, b, target
        time.sleep(0.3)  # для наглядності

    print(f"Число {target} не знайдено.")
    return -1, None, None


if __name__ == "__main__":
    arr = [random.randint(0, 99) for _ in range(100)]
    print("Початковий масив (без сортування):")
    print(arr)

    block_size = 10
    blocks, index = split_array_to_index_blocks(arr, block_size)

    print("\nІндексна таблиця (мінімум і максимум у кожному блоці):")
    for info in index:
        print(f"Блок {info['block_num']}: [{info['min']}, {info['max']}]")

    for i, block in enumerate(blocks):
        print(f"Блок {i} елементи: {block}")

    target = int(input("\nВведіть число для пошуку: "))
    pos, block_num, val = search_in_blocks_unordered(blocks, index, target)