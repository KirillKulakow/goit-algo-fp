class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def __str__(self):
        """Повертає рядкове представлення списку"""
        elements = []
        current = self.head
        while current:
            elements.append(str(current.data))
            current = current.next
        return " -> ".join(elements) if elements else "Список порожній"

    def append(self, data):
        """Додає елемент в кінець списку"""
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def print_list(self):
        """Виводить список на екран"""
        current = self.head
        elements = []
        while current:
            elements.append(str(current.data))
            current = current.next
        print(" -> ".join(elements) if elements else "Список порожній")

    def reverse(self):
        """Реверсує список, змінюючи посилання між вузлами"""
        prev = None
        current = self.head

        while current:
            next_node = current.next  # Зберігаємо наступний вузол
            current.next = prev  # Змінюємо посилання на попередній
            prev = current  # Переміщуємо prev вперед
            current = next_node  # Переміщуємо current вперед

        self.head = prev  # Новий head - це колишній останній елемент

    def merge_sort(self):
        """Сортує список методом злиття"""
        if not self.head or not self.head.next:
            return
        self.head = self._merge_sort_recursive(self.head)

    def _merge_sort_recursive(self, head):
        """Рекурсивна функція сортування злиттям"""
        if not head or not head.next:
            return head

        # Знаходимо середину списку
        middle = self._get_middle(head)
        next_to_middle = middle.next
        middle.next = None

        # Рекурсивно сортуємо дві половини
        left = self._merge_sort_recursive(head)
        right = self._merge_sort_recursive(next_to_middle)

        # Об'єднуємо відсортовані половини
        return self._merge(left, right)

    @staticmethod
    def _get_middle(head):
        """Знаходить середину списку (метод двох вказівників)"""
        if not head:
            return head

        slow = head
        fast = head

        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next

        return slow

    def _merge(self, left, right):
        """Об'єднує два відсортовані списки"""
        if not left:
            return right
        if not right:
            return left

        if left.data <= right.data:
            result = left
            result.next = self._merge(left.next, right)
        else:
            result = right
            result.next = self._merge(left, right.next)

        return result

    def insertion_sort(self):
        """Альтернативне сортування вставками"""
        if not self.head or not self.head.next:
            return

        sorted_head = None
        current = self.head

        while current:
            next_node = current.next
            sorted_head = self._sorted_insert(sorted_head, current)
            current = next_node

        self.head = sorted_head

    @staticmethod
    def _sorted_insert(sorted_head, new_node):
        """Вставляє вузол у відсортований список"""
        if not sorted_head or sorted_head.data >= new_node.data:
            new_node.next = sorted_head
            return new_node

        current = sorted_head
        while current.next and current.next.data < new_node.data:
            current = current.next

        new_node.next = current.next
        current.next = new_node

        return sorted_head