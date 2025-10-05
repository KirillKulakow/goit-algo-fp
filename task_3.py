import heapq
from collections import defaultdict
import sys


class Graph:
    """
    Клас для представлення зваженого графа
    """

    def __init__(self, vertices):
        self.V = vertices  # Кількість вершин
        self.graph = defaultdict(list)  # Список суміжності

    def __str__(self):
        result = []
        for vertex in sorted(self.graph.keys()):
            edges = self.graph[vertex]
            edges_str = ", ".join([f"{v}(вага:{w})" for v, w in edges])
            result.append(f"Вершина {vertex}: {edges_str if edges else 'немає ребер'}")
        return "\n".join(result)

    def add_edge(self, u, v, weight):
        """
        Додає ребро до графа

        Args:
            u: початкова вершина
            v: кінцева вершина
            weight: вага ребра
        """
        self.graph[u].append((v, weight))


class MinHeap:
    """
    Реалізація бінарної мін-купи (піраміди) для алгоритму Дейкстри
    """

    def __init__(self):
        self.heap = []
        self.pos = {}  # Позиції елементів у купі

    def is_empty(self):
        """Перевіряє чи купа порожня"""
        return len(self.heap) == 0

    def insert(self, vertex, distance):
        """
        Вставляє елемент у купу

        Args:
            vertex: вершина
            distance: відстань до вершини
        """
        heapq.heappush(self.heap, (distance, vertex))
        self.pos[vertex] = distance

    def extract_min(self):
        """
        Витягує мінімальний елемент з купи

        Returns:
            Кортеж (відстань, вершина)
        """
        if self.is_empty():
            return None
        distance, vertex = heapq.heappop(self.heap)
        return distance, vertex

    def decrease_key(self, vertex, new_distance):
        """
        Зменшує ключ (відстань) для вершини

        Args:
            vertex: вершина
            new_distance: нова відстань
        """
        self.insert(vertex, new_distance)


def dijkstra(graph, start_vertex):
    """
    Алгоритм Дейкстри з використанням бінарної купи

    Args:
        graph: об'єкт класу Graph
        start_vertex: початкова вершина

    Returns:
        distances: словник з найкоротшими відстанями
        previous: словник з попередніми вершинами для відновлення шляху
    """
    distances = {v: float('inf') for v in range(graph.V)}
    distances[start_vertex] = 0

    previous = {v: None for v in range(graph.V)}

    min_heap = MinHeap()

    for vertex in range(graph.V):
        min_heap.insert(vertex, distances[vertex])

    visited = set()

    print("\n" + "=" * 60)
    print("ПРОЦЕС ВИКОНАННЯ АЛГОРИТМУ ДЕЙКСТРИ")
    print("=" * 60)

    iteration = 0

    while not min_heap.is_empty():
        current_distance, current_vertex = min_heap.extract_min()

        if current_vertex in visited:
            continue

        visited.add(current_vertex)
        iteration += 1

        print(f"\nІтерація {iteration}:")
        print(f"  Обробляємо вершину: {current_vertex}")
        print(f"  Поточна відстань: {current_distance}")

        if current_distance == float('inf'):
            break

        for neighbor, weight in graph.graph[current_vertex]:
            if neighbor not in visited:
                new_distance = distances[current_vertex] + weight

                if new_distance < distances[neighbor]:
                    old_distance = distances[neighbor]
                    distances[neighbor] = new_distance
                    previous[neighbor] = current_vertex
                    min_heap.decrease_key(neighbor, new_distance)

                    print(f"  → Оновлено відстань до вершини {neighbor}: "
                          f"{old_distance if old_distance != float('inf') else '∞'} → {new_distance} "
                          f"(через вершину {current_vertex})")

    return distances, previous


def get_shortest_path(previous, start, end):
    """
    Відновлює найкоротший шлях від початкової до кінцевої вершини

    Args:
        previous: словник попередніх вершин
        start: початкова вершина
        end: кінцева вершина

    Returns:
        Список вершин, що утворюють шлях
    """
    path = []
    current = end

    while current is not None:
        path.append(current)
        current = previous[current]

    path.reverse()

    # Перевіряємо, чи існує шлях
    if path[0] != start:
        return None

    return path


def print_results(graph, start_vertex, distances, previous):
    """
    Виводить результати роботи алгоритму

    Args:
        graph: об'єкт графа
        start_vertex: початкова вершина
        distances: словник відстаней
        previous: словник попередніх вершин
    """
    print("\n" + "=" * 60)
    print(f"РЕЗУЛЬТАТИ: НАЙКОРОТШІ ШЛЯХИ ВІД ВЕРШИНИ {start_vertex}")
    print("=" * 60)

    for vertex in range(graph.V):
        if distances[vertex] == float('inf'):
            print(f"\nВершина {vertex}: НЕДОСЯЖНА")
        else:
            path = get_shortest_path(previous, start_vertex, vertex)
            path_str = " → ".join(map(str, path))
            print(f"\nВершина {vertex}:")
            print(f"  Відстань: {distances[vertex]}")
            print(f"  Шлях: {path_str}")

    print("\n" + "=" * 60)


def create_example_graph():
    """
    Створює приклад графа для демонстрації

    Returns:
        Об'єкт графа
    """
    # Граф з 9 вершин
    g = Graph(9)

    # Додаємо ребра (вершина1, вершина2, вага)
    edges = [
        (0, 1, 4),
        (0, 7, 8),
        (1, 2, 8),
        (1, 7, 11),
        (2, 3, 7),
        (2, 5, 4),
        (2, 8, 2),
        (3, 4, 9),
        (3, 5, 14),
        (4, 5, 10),
        (5, 6, 2),
        (6, 7, 1),
        (6, 8, 6),
        (7, 8, 7)
    ]

    for u, v, w in edges:
        g.add_edge(u, v, w)
        g.add_edge(v, u, w)  # Граф неорієнтований

    return g


def main():
    """
    Головна функція програми
    """
    print("\n" + "=" * 60)
    print(" " * 15 + "АЛГОРИТМ ДЕЙКСТРИ")
    print(" " * 10 + "з використанням бінарної купи")
    print("=" * 60)

    # Створюємо граф
    print("\n📊 Створення графа...")
    graph = create_example_graph()

    # Виводимо структуру графа
    print("\n" + "=" * 60)
    print("СТРУКТУРА ГРАФА (СПИСОК СУМІЖНОСТІ)")
    print("=" * 60)
    print(graph)

    # Вибір початкової вершини
    print("\n" + "-" * 60)
    start_vertex = 0
    print(f"🚀 Початкова вершина: {start_vertex}")
    print("-" * 60)

    # Виконуємо алгоритм Дейкстри
    distances, previous = dijkstra(graph, start_vertex)

    # Виводимо результати
    print_results(graph, start_vertex, distances, previous)

    # Додатковий приклад: знаходження конкретного шляху
    print("\n" + "=" * 60)
    print("ПРИКЛАД: Найкоротший шлях від вершини 0 до вершини 4")
    print("=" * 60)
    target = 4
    path = get_shortest_path(previous, start_vertex, target)
    if path:
        print(f"Шлях: {' → '.join(map(str, path))}")
        print(f"Довжина шляху: {distances[target]}")

        # Детальна інформація про шлях
        print("\nДеталі шляху:")
        for i in range(len(path) - 1):
            current = path[i]
            next_vertex = path[i + 1]
            # Знаходимо вагу ребра
            for neighbor, weight in graph.graph[current]:
                if neighbor == next_vertex:
                    print(f"  {current} → {next_vertex}: вага = {weight}")
                    break
    else:
        print(f"Шлях до вершини {target} не існує")

    print("\n" + "=" * 60)


if __name__ == "__main__":
    main()