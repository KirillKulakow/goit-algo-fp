def greedy_algorithm(items, budget) -> tuple:
    """
    Жадібний алгоритм для вибору страв з максимальним співвідношенням калорій до вартості.

    Args:
        items: словник страв з вартістю та калорійністю
        budget: доступний бюджет

    Returns:
        tuple: (список вибраних страв, загальна калорійність, витрачена сума)
    """
    # Створюємо список з співвідношенням калорій до вартості
    efficiency = []
    for name, info in items.items():
        ratio = info["calories"] / info["cost"]
        efficiency.append((ratio, name, info["cost"], info["calories"]))

    # Сортуємо за ефективністю (калорії/вартість) у спадному порядку
    efficiency.sort(reverse=True)

    selected_items = []
    total_cost = 0
    total_calories = 0

    # Вибираємо страви, поки вистачає бюджету
    for ratio, name, cost, calories in efficiency:
        if total_cost + cost <= budget:
            selected_items.append(name)
            total_cost += cost
            total_calories += calories

    return selected_items, total_calories, total_cost


def dynamic_programming(items, budget):
    """
    Алгоритм динамічного програмування для оптимального вибору страв.

    Args:
        items: словник страв з вартістю та калорійністю
        budget: доступний бюджет

    Returns:
        tuple: (список вибраних страв, загальна калорійність, витрачена сума)
    """
    # Перетворюємо словник на списки для зручності
    item_names = list(items.keys())
    n = len(item_names)

    # Створюємо таблицю DP
    # dp[i][w] = максимальна калорійність з перших i страв при бюджеті w
    dp = [[0 for _ in range(budget + 1)] for _ in range(n + 1)]

    # Заповнюємо таблицю
    for i in range(1, n + 1):
        item_name = item_names[i - 1]
        cost = items[item_name]["cost"]
        calories = items[item_name]["calories"]

        for w in range(budget + 1):
            # Варіант 1: не беремо поточну страву
            dp[i][w] = dp[i - 1][w]

            # Варіант 2: беремо поточну страву (якщо вистачає бюджету)
            if cost <= w:
                dp[i][w] = max(dp[i][w], dp[i - 1][w - cost] + calories)

    # Відновлюємо оптимальний набір страв
    selected_items = []
    w = budget
    total_calories = dp[n][budget]

    for i in range(n, 0, -1):
        # Якщо значення змінилось, значить ми взяли цю страву
        if dp[i][w] != dp[i - 1][w]:
            item_name = item_names[i - 1]
            selected_items.append(item_name)
            w -= items[item_name]["cost"]

    selected_items.reverse()  # Повертаємо в правильному порядку

    # Підраховуємо витрачену суму
    total_cost = sum(items[item]["cost"] for item in selected_items)

    return selected_items, total_calories, total_cost


def compare_algorithms(items, budget):
    """
    Порівнює результати жадібного алгоритму та динамічного програмування.

    Args:
        items: словник страв
        budget: бюджет
    """
    print(f"Бюджет: {budget} грн")
    print("=" * 60)

    # Жадібний алгоритм
    greedy_result = greedy_algorithm(items, budget)
    print("\nЖадібний алгоритм:")
    print(f"Вибрані страви: {greedy_result[0]}")
    print(f"Загальна калорійність: {greedy_result[1]} калорій")
    print(f"Витрачено: {greedy_result[2]} грн")

    # Динамічне програмування
    dp_result = dynamic_programming(items, budget)
    print("\nДинамічне програмування:")
    print(f"Вибрані страви: {dp_result[0]}")
    print(f"Загальна калорійність: {dp_result[1]} калорій")
    print(f"Витрачено: {dp_result[2]} грн")

    # Порівняння
    print("\n" + "=" * 60)
    if dp_result[1] > greedy_result[1]:
        diff = dp_result[1] - greedy_result[1]
        print(f"Динамічне програмування дало кращий результат на {diff} калорій")
    elif dp_result[1] == greedy_result[1]:
        print("Обидва алгоритми дали однаковий результат")
    else:
        print("Жадібний алгоритм дав кращий результат (що неможливо теоретично)")


# Тестування
if __name__ == "__main__":
    # Дані про їжу
    items = {
        "pizza": {"cost": 50, "calories": 300},
        "hamburger": {"cost": 40, "calories": 250},
        "hot-dog": {"cost": 30, "calories": 200},
        "pepsi": {"cost": 10, "calories": 100},
        "cola": {"cost": 15, "calories": 220},
        "potato": {"cost": 25, "calories": 350}
    }

    # Тестуємо з різними бюджетами
    test_budgets = [50, 75, 100, 125]

    for budget in test_budgets:
        compare_algorithms(items, budget)
        print("\n" + "#" * 60 + "\n")

    # Детальний аналіз для бюджету 100
    print("ДЕТАЛЬНИЙ АНАЛІЗ ДЛЯ БЮДЖЕТУ 100:")
    print("=" * 60)

    budget = 100

    # Показуємо ефективність кожної страви
    print("\nЕфективність страв (калорії/грн):")
    for name, info in items.items():
        efficiency = info["calories"] / info["cost"]
        print(f"{name:12} - {efficiency:.2f} кал/грн (вартість: {info['cost']} грн, калорії: {info['calories']})")

    print("\n" + "=" * 60)
    compare_algorithms(items, budget)