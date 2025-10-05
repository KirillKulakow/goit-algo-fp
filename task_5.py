import uuid
import networkx as nx
import matplotlib.pyplot as plt
from collections import deque


class Node:
    """Клас для вузла бінарного дерева"""

    def __init__(self, key, color="skyblue"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())


def add_edges(graph, node, pos, x=0, y=0, layer=1):
    """Рекурсивно додає ребра до графа та обчислює позиції вузлів"""
    if node is not None:
        graph.add_node(node.id, color=node.color, label=node.val)
        if node.left:
            graph.add_edge(node.id, node.left.id)
            l = x - 1 / 2 ** layer
            pos[node.left.id] = (l, y - 1)
            add_edges(graph, node.left, pos, x=l, y=y - 1, layer=layer + 1)
        if node.right:
            graph.add_edge(node.id, node.right.id)
            r = x + 1 / 2 ** layer
            pos[node.right.id] = (r, y - 1)
            add_edges(graph, node.right, pos, x=r, y=y - 1, layer=layer + 1)
    return graph


def draw_tree(tree_root, title="Бінарне дерево"):
    """Малює бінарне дерево"""
    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}
    tree = add_edges(tree, tree_root, pos)

    colors = [node[1]['color'] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]['label'] for node in tree.nodes(data=True)}

    plt.figure(figsize=(12, 8))
    nx.draw(tree, pos=pos, labels=labels, arrows=False,
            node_size=2500, node_color=colors, font_size=14,
            font_weight='bold', font_color='white', edge_color='gray',
            width=2)
    plt.title(title, fontsize=18, fontweight='bold', pad=20)
    plt.margins(0.1)
    plt.show()


def generate_color(step, total_steps):
    """
    Генерує колір у форматі #RRGGBB залежно від кроку обходу
    Від темного (#1a1a2e) до світлого (#eee)

    Args:
        step: поточний крок обходу (0-based)
        total_steps: загальна кількість кроків

    Returns:
        Колір у форматі #RRGGBB
    """
    # Нормалізуємо крок до діапазону [0, 1]
    ratio = step / max(total_steps - 1, 1)

    # Початковий темний колір (темно-синій)
    start_r, start_g, start_b = 26, 26, 46  # #1a1a2e

    # Кінцевий світлий колір (світло-блакитний)
    end_r, end_g, end_b = 100, 200, 255  # #64c8ff

    # Інтерполяція кольорів
    r = int(start_r + (end_r - start_r) * ratio)
    g = int(start_g + (end_g - start_g) * ratio)
    b = int(start_b + (end_b - start_b) * ratio)

    # Формуємо hex-колір
    return f"#{r:02x}{g:02x}{b:02x}"


def count_nodes(root):
    """Підраховує кількість вузлів у дереві"""
    if root is None:
        return 0
    return 1 + count_nodes(root.left) + count_nodes(root.right)


def dfs_traversal(root):
    """
    Обхід дерева в глибину (DFS) з використанням Stack

    Args:
        root: корінь дерева

    Returns:
        Список кортежів (вузол, порядковий_номер)
    """
    if root is None:
        return []

    # Стек для обходу (використовуємо список як стек)
    stack = [root]
    visited = []
    order = 0

    print("\n" + "=" * 60)
    print("ОБХІД В ГЛИБИНУ (DFS) - використання Stack")
    print("=" * 60)
    print("\nПроцес обходу:")

    while stack:
        # Витягуємо вузол зі стека (pop - останній доданий)
        node = stack.pop()

        print(f"  Крок {order + 1}: Відвідуємо вузол {node.val}")
        visited.append((node, order))
        order += 1

        # ВАЖЛИВО: додаємо спочатку правого, потім лівого,
        # щоб лівий обробився першим (стек = LIFO)
        if node.right:
            stack.append(node.right)
            print(f"    → Додаємо правого нащадка {node.right.val} до stack")

        if node.left:
            stack.append(node.left)
            print(f"    → Додаємо лівого нащадка {node.left.val} до stack")

        if stack:
            print(f"    stack: {[n.val for n in stack]}")
        else:
            print(f"    stack порожній")

    print("\nПорядок обходу DFS:", [node.val for node, _ in visited])
    print("=" * 60)

    return visited


def bfs_traversal(root):
    """
    Обхід дерева в ширину (BFS) з використанням QUEUE

    Args:
        root: корінь дерева

    Returns:
        Список кортежів (вузол, порядковий_номер)
    """
    if root is None:
        return []

    # Черга для обходу (використовуємо deque)
    queue = deque([root])
    visited = []
    order = 0

    print("\n" + "=" * 60)
    print("ОБХІД В ШИРИНУ (BFS) - використання QUEUE")
    print("=" * 60)
    print("\nПроцес обходу:")

    while queue:
        # Витягуємо вузол з черги (popleft - перший доданий)
        node = queue.popleft()

        print(f"  Крок {order + 1}: Відвідуємо вузол {node.val}")
        visited.append((node, order))
        order += 1

        # Додаємо дітей до черги (спочатку лівого, потім правого)
        if node.left:
            queue.append(node.left)
            print(f"    → Додаємо лівого нащадка {node.left.val} до черги")

        if node.right:
            queue.append(node.right)
            print(f"    → Додаємо правого нащадка {node.right.val} до черги")

        if queue:
            print(f"    Черга: {[n.val for n in queue]}")
        else:
            print(f"    Черга порожня")

    print("\nПорядок обходу BFS:", [node.val for node, _ in visited])
    print("=" * 60)

    return visited


def visualize_traversal(root, traversal_order, traversal_type):
    """
    Візуалізує обхід дерева з кольоровим кодуванням

    Args:
        root: корінь дерева
        traversal_order: список (вузол, порядок) з результатом обходу
        traversal_type: тип обходу ("DFS" або "BFS")
    """
    total_steps = len(traversal_order)

    # Встановлюємо кольори для кожного вузла
    for node, order in traversal_order:
        node.color = generate_color(order, total_steps)

    # Малюємо дерево
    title = f"Обхід дерева: {traversal_type}\n"
    title += f"Послідовність кольорів від темного (крок 1) до світлого (крок {total_steps})"
    draw_tree(root, title)


def create_example_tree():
    """
    Створює приклад бінарного дерева для демонстрації

    Returns:
        Корінь дерева
    """
    root = Node(1)
    root.left = Node(2)
    root.right = Node(3)
    root.left.left = Node(4)
    root.left.right = Node(5)
    root.right.left = Node(6)
    root.right.right = Node(7)
    root.left.left.left = Node(8)
    root.left.left.right = Node(9)

    return root


def reset_tree_colors(root, color="skyblue"):
    """
    Скидає кольори всіх вузлів дерева

    Args:
        root: корінь дерева
        color: новий колір для всіх вузлів
    """
    if root is None:
        return

    root.color = color
    reset_tree_colors(root.left, color)
    reset_tree_colors(root.right, color)


def main():
    """
    Головна функція програми
    """
    print("\n" + "=" * 60)
    print(" " * 10 + "ВІЗУАЛІЗАЦІЯ ОБХОДІВ БІНАРНОГО ДЕРЕВА")
    print(" " * 15 + "DFS (STACK) та BFS (QUEUE)")
    print("=" * 60)

    # Створюємо дерево
    print("\n📊 Створення бінарного дерева...")
    root = create_example_tree()
    total_nodes = count_nodes(root)
    print(f"✓ Дерево створено. Кількість вузлів: {total_nodes}")

    # Показуємо початкове дерево
    print("\n🌳 Початкове дерево (без обходу):")
    draw_tree(root, "Початкове бінарне дерево")

    # === DFS ОБХІД ===
    print("\n" + "🔍" * 30)
    print("ЧАСТИНА 1: ОБХІД В ГЛИБИНУ (DFS)")
    print("🔍" * 30)

    # Скидаємо кольори перед DFS
    reset_tree_colors(root)

    # Виконуємо DFS
    dfs_order = dfs_traversal(root)

    # Візуалізуємо DFS
    print("\n📊 Візуалізація DFS обходу...")
    visualize_traversal(root, dfs_order, "DFS (Depth-First Search)")

    # === BFS ОБХІД ===
    print("\n" + "🔍" * 30)
    print("ЧАСТИНА 2: ОБХІД В ШИРИНУ (BFS)")
    print("🔍" * 30)

    # Скидаємо кольори перед BFS
    reset_tree_colors(root)

    # Виконуємо BFS
    bfs_order = bfs_traversal(root)

    # Візуалізуємо BFS
    print("\n📊 Візуалізація BFS обходу...")
    visualize_traversal(root, bfs_order, "BFS (Breadth-First Search)")

    # Порівняння
    print("\n" + "=" * 60)
    print("ПОРІВНЯННЯ ОБХОДІВ")
    print("=" * 60)
    print(f"DFS послідовність: {[node.val for node, _ in dfs_order]}")
    print(f"BFS послідовність: {[node.val for node, _ in bfs_order]}")


if __name__ == "__main__":
    main()