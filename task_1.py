from modules.linked_list import LinkedList

def merge_two_sorted_lists(list1, list2):
    """
    Об'єднує два відсортовані однозв'язні списки в один відсортований список

    Args:
        list1: Перший відсортований LinkedList
        list2: Другий відсортований LinkedList

    Returns:
        Новий LinkedList з об'єднаними відсортованими елементами
    """
    result = LinkedList()

    if not list1.head:
        result.head = list2.head
        return result
    if not list2.head:
        result.head = list1.head
        return result

    if list1.head.data <= list2.head.data:
        result.head = list1.head
        current1 = list1.head.next
        current2 = list2.head
    else:
        result.head = list2.head
        current1 = list1.head
        current2 = list2.head.next

    current = result.head

    # Об'єднуємо списки
    while current1 and current2:
        if current1.data <= current2.data:
            current.next = current1
            current1 = current1.next
        else:
            current.next = current2
            current2 = current2.next
        current = current.next

    # Додаємо залишок
    if current1:
        current.next = current1
    if current2:
        current.next = current2

    return result


if __name__ == "__main__":
    print("=" * 50)
    print("1. РЕВЕРСУВАННЯ СПИСКУ")
    print("=" * 50)

    lst = LinkedList()
    for val in [1, 2, 3, 4, 5]:
        lst.append(val)

    print("Оригінальний список:")
    lst.print_list()

    lst.reverse()
    print("\nПісля реверсування:")
    lst.print_list()

    print("\n" + "=" * 50)
    print("2. СОРТУВАННЯ ЗЛИТТЯМ")
    print("=" * 50)

    lst2 = LinkedList()
    for val in [5, 2, 8, 1, 9, 3]:
        lst2.append(val)

    print("Несортований список:")
    lst2.print_list()

    lst2.merge_sort()
    print("\nПісля сортування злиттям:")
    lst2.print_list()

    print("\n" + "=" * 50)
    print("3. СОРТУВАННЯ ВСТАВКАМИ")
    print("=" * 50)

    lst3 = LinkedList()
    for val in [7, 3, 9, 1, 4]:
        lst3.append(val)

    print("Несортований список:")
    lst3.print_list()

    lst3.insertion_sort()
    print("\nПісля сортування вставками:")
    lst3.print_list()

    print("\n" + "=" * 50)
    print("4. ОБ'ЄДНАННЯ ДВОХ ВІДСОРТОВАНИХ СПИСКІВ")
    print("=" * 50)

    lst4 = LinkedList()
    for val in [1, 3, 5, 7]:
        lst4.append(val)

    lst5 = LinkedList()
    for val in [2, 4, 6, 8]:
        lst5.append(val)

    print("Перший відсортований список:")
    lst4.print_list()

    print("\nДругий відсортований список:")
    lst5.print_list()

    merged = merge_two_sorted_lists(lst4, lst5)
    print("\nОб'єднаний відсортований список:")
    merged.print_list()

    print("\n" + "=" * 50)
    print("5. ДОДАТКОВИЙ ПРИКЛАД")
    print("=" * 50)

    lst6 = LinkedList()
    for val in [10, 30, 50]:
        lst6.append(val)

    lst7 = LinkedList()
    for val in [5, 15, 25, 35, 45]:
        lst7.append(val)

    print("Список 1:")
    lst6.print_list()

    print("\nСписок 2:")
    lst7.print_list()

    merged2 = merge_two_sorted_lists(lst6, lst7)
    print("\nОб'єднаний список:")
    merged2.print_list()