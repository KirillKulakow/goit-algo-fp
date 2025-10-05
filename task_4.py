import uuid
import networkx as nx
import matplotlib.pyplot as plt


class Node:
    def __init__(self, key, color="skyblue"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())


def add_edges(graph, node, pos, x=0, y=0, layer=1):
    """
    Рекурсивно додає ребра до графа та обчислює позиції вузлів

    Args:
        graph: граф NetworkX
        node: поточний вузол
        pos: словник позицій вузлів
        x: координати поточного вузла
        y: координати поточного вузла
        layer: рівень глибини дерева

    Returns:
        Оновлений граф
    """
    if node is not None:
        # Додаємо вузол до графа
        graph.add_node(node.id, color=node.color, label=node.val)

        # Обробляємо ліву дитину
        if node.left:
            graph.add_edge(node.id, node.left.id)
            l = x - 1 / 2 ** layer  # Зміщення вліво
            pos[node.left.id] = (l, y - 1)
            add_edges(graph, node.left, pos, x=l, y=y - 1, layer=layer + 1)

        # Обробляємо праву дитину
        if node.right:
            graph.add_edge(node.id, node.right.id)
            r = x + 1 / 2 ** layer  # Зміщення вправо
            pos[node.right.id] = (r, y - 1)
            add_edges(graph, node.right, pos, x=r, y=y - 1, layer=layer + 1)

    return graph


def draw_tree(tree_root, title="Бінарне дерево"):
    """
    Малює бінарне дерево

    Args:
        tree_root: корінь дерева
        title: назва графіка
    """
    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}
    tree = add_edges(tree, tree_root, pos)

    colors = [node[1]['color'] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]['label'] for node in tree.nodes(data=True)}

    plt.figure(figsize=(10, 6))
    nx.draw(tree, pos=pos, labels=labels, arrows=False,
            node_size=2500, node_color=colors, font_size=16,
            font_weight='bold', font_color='white')
    plt.title(title, fontsize=16, fontweight='bold')
    plt.show()


def heap_to_tree(heap, index=0):
    """
    Перетворює масив (купу) у бінарне дерево

    Args:
        heap: список елементів купи
        index: поточний індекс у масиві

    Returns:
        Корінь дерева (Node)
    """
    if index >= len(heap):
        return None

    # Визначаємо колір: мінімальний елемент - червоний, інші - градієнт
    if index == 0:
        color = "#FF6B6B"  # Червоний для кореня (мін елемент)
    elif index <= 2:
        color = "#4ECDC4"  # Бірюзовий для другого рівня
    elif index <= 6:
        color = "#45B7D1"  # Синій для третього рівня
    else:
        color = "#96CEB4"  # Зелений для інших

    # Створюємо вузол
    node = Node(heap[index], color=color)

    # Обчислюємо індекси лівої та правої дитини
    left_index = 2 * index + 1
    right_index = 2 * index + 2

    # Рекурсивно створюємо ліве та праве піддерево
    node.left = heap_to_tree(heap, left_index)
    node.right = heap_to_tree(heap, right_index)

    return node


def visualize_heap(heap, heap_type="min"):
    """
    Візуалізує бінарну купу (мін-купу або макс-купу)

    Args:
        heap: список елементів купи
        heap_type: тип купи ("min" або "max")
    """
    if not heap:
        print("Купа порожня!")
        return

    print("=" * 60)
    print(f"ВІЗУАЛІЗАЦІЯ БІНАРНОЇ КУПИ ({heap_type.upper()}-HEAP)")
    print("=" * 60)
    print(f"Масив купи: {heap}")
    print(f"Кількість елементів: {len(heap)}")
    print(f"Корінь (мінімум/максимум): {heap[0]}")
    print("=" * 60)

    # Перетворюємо купу в дерево
    root = heap_to_tree(heap)

    # Малюємо дерево
    title = f"Бінарна {'мін-' if heap_type == 'min' else 'макс-'}купа"
    draw_tree(root, title=title)


def build_min_heap(arr):
    """
    Будує мін-купу з масиву

    Args:
        arr: вхідний масив

    Returns:
        Відсортований масив у вигляді мін-купи
    """
    import heapq
    heap = arr.copy()
    heapq.heapify(heap)
    return heap


def build_max_heap(arr):
    """
    Будує макс-купу з масиву

    Args:
        arr: вхідний масив

    Returns:
        Відсортований масив у вигляді макс-купи
    """
    import heapq
    # Для макс-купи інвертуємо значення
    heap = [-x for x in arr]
    heapq.heapify(heap)
    return [-x for x in heap]


def demonstrate_heap_operations():
    """
    Демонстрація різних операцій з купою
    """
    print("\n" + "=" * 60)
    print(" " * 15 + "ДЕМОНСТРАЦІЯ РОБОТИ З КУПОЮ")
    print("=" * 60)

    # Приклад 1: Мін-купа
    print("\n1️⃣  МІН-КУПА (MIN-HEAP)")
    print("-" * 60)
    array1 = [5, 3, 8, 1, 9, 2, 7, 4, 6]
    print(f"Початковий масив: {array1}")
    min_heap = build_min_heap(array1)
    print(f"Після побудови мін-купи: {min_heap}")
    visualize_heap(min_heap, "min")

    # Приклад 2: Макс-купа
    print("\n2️⃣  МАКС-КУПА (MAX-HEAP)")
    print("-" * 60)
    array2 = [5, 3, 8, 1, 9, 2, 7, 4, 6]
    print(f"Початковий масив: {array2}")
    max_heap = build_max_heap(array2)
    print(f"Після побудови макс-купи: {max_heap}")
    visualize_heap(max_heap, "max")

    # Приклад 3: Пряма візуалізація готової купи
    print("\n3️⃣  ПРИКЛАД ІДЕАЛЬНОЇ МІН-КУПИ")
    print("-" * 60)
    perfect_min_heap = [1, 3, 2, 7, 4, 5, 6, 15, 10, 8, 9]
    print(f"Готова мін-купа: {perfect_min_heap}")
    visualize_heap(perfect_min_heap, "min")


def interactive_heap_builder():
    """
    Інтерактивний конструктор купи
    """
    print("\n" + "=" * 60)
    print(" " * 15 + "ІНТЕРАКТИВНИЙ КОНСТРУКТОР КУПИ")
    print("=" * 60)
    print("\nВведіть елементи купи (числа через пробіл):")
    print("Приклад: 5 3 8 1 9 2 7")

    try:
        user_input = input("\n➤ Введіть числа: ")
        elements = list(map(int, user_input.split()))

        if not elements:
            print("⚠️  Масив порожній!")
            return

        print("\nВиберіть тип купи:")
        print("  1 - Мін-купа (мінімум у корені)")
        print("  2 - Макс-купа (максимум у корені)")

        choice = input("\n➤ Ваш вибір (1 або 2): ")

        if choice == "1":
            heap = build_min_heap(elements)
            visualize_heap(heap, "min")
        elif choice == "2":
            heap = build_max_heap(elements)
            visualize_heap(heap, "max")
        else:
            print("⚠️  Невірний вибір!")

    except ValueError:
        print("⚠️  Помилка! Введіть коректні числа.")
    except Exception as e:
        print(f"⚠️  Помилка: {e}")


# Головна програма
if __name__ == "__main__":
    demonstrate_heap_operations()

    # interactive_heap_builder()