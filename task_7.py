import random
import matplotlib.pyplot as plt
import numpy as np
from collections import defaultdict
from tabulate import tabulate


def analytical_probabilities():
    """
    Повертає аналітичні (теоретичні) ймовірності для суми двох кубиків.

    Returns:
        dict: словник з сумами та їх теоретичними ймовірностями
    """
    probabilities = {
        2: 1 / 36,  # (1,1)
        3: 2 / 36,  # (1,2), (2,1)
        4: 3 / 36,  # (1,3), (2,2), (3,1)
        5: 4 / 36,  # (1,4), (2,3), (3,2), (4,1)
        6: 5 / 36,  # (1,5), (2,4), (3,3), (4,2), (5,1)
        7: 6 / 36,  # (1,6), (2,5), (3,4), (4,3), (5,2), (6,1)
        8: 5 / 36,  # (2,6), (3,5), (4,4), (5,3), (6,2)
        9: 4 / 36,  # (3,6), (4,5), (5,4), (6,3)
        10: 3 / 36,  # (4,6), (5,5), (6,4)
        11: 2 / 36,  # (5,6), (6,5)
        12: 1 / 36  # (6,6)
    }
    return probabilities


def monte_carlo_simulation(num_rolls=10000):
    """
    Симулює кидання двох кубиків методом Монте-Карло.

    Args:
        num_rolls: кількість кидків для симуляції

    Returns:
        dict: словник з підрахунком кожної суми
    """
    sum_counts = defaultdict(int)

    for _ in range(num_rolls):
        die1 = random.randint(1, 6)
        die2 = random.randint(1, 6)
        dice_sum = die1 + die2
        sum_counts[dice_sum] += 1

    return dict(sum_counts)


def calculate_probabilities(sum_counts, total_rolls):
    """
    Обчислює ймовірності на основі підрахунку сум.

    Args:
        sum_counts: словник з підрахунками сум
        total_rolls: загальна кількість кидків

    Returns:
        dict: словник з ймовірностями кожної суми
    """
    probabilities = {}
    for sum_value in range(2, 13):
        count = sum_counts.get(sum_value, 0)
        probabilities[sum_value] = count / total_rolls
    return probabilities


def create_comparison_table(monte_carlo_probs, analytical_probs):
    """
    Створює порівняльну таблицю результатів.

    Args:
        monte_carlo_probs: ймовірності з симуляції
        analytical_probs: теоретичні ймовірності

    Returns:
        list: дані для таблиці
    """
    table_data = []

    for sum_value in range(2, 13):
        mc_prob = monte_carlo_probs[sum_value]
        anal_prob = analytical_probs[sum_value]
        difference = abs(mc_prob - anal_prob)

        table_data.append([
            sum_value,
            f"{mc_prob:.4f} ({mc_prob * 100:.2f}%)",
            f"{anal_prob:.4f} ({anal_prob * 100:.2f}%)",
            f"{difference:.4f} ({difference * 100:.2f}%)"
        ])

    return table_data


def visualize_results(monte_carlo_probs, analytical_probs, num_rolls):
    """
    Створює графіки для візуалізації результатів.

    Args:
        monte_carlo_probs: ймовірності з симуляції
        analytical_probs: теоретичні ймовірності
        num_rolls: кількість кидків
    """
    sums = list(range(2, 13))
    mc_values = [monte_carlo_probs[s] * 100 for s in sums]
    anal_values = [analytical_probs[s] * 100 for s in sums]

    # Створюємо фігуру з двома підграфіками
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

    # Перший графік - порівняння стовпчиками
    x = np.arange(len(sums))
    width = 0.35

    bars1 = ax1.bar(x - width / 2, mc_values, width, label='Монте-Карло', alpha=0.8, color='blue')
    bars2 = ax1.bar(x + width / 2, anal_values, width, label='Аналітичні', alpha=0.8, color='red')

    ax1.set_xlabel('Сума на кубиках', fontsize=12)
    ax1.set_ylabel('Ймовірність (%)', fontsize=12)
    ax1.set_title(f'Порівняння ймовірностей\n(Кількість кидків: {num_rolls:,})', fontsize=14)
    ax1.set_xticks(x)
    ax1.set_xticklabels(sums)
    ax1.legend()
    ax1.grid(True, alpha=0.3)

    # Додаємо значення на стовпчики
    for bar in bars1:
        height = bar.get_height()
        ax1.text(bar.get_x() + bar.get_width() / 2., height,
                 f'{height:.1f}%', ha='center', va='bottom', fontsize=8)

    # Другий графік - лінійний для кращого порівняння
    ax2.plot(sums, mc_values, 'o-', label='Монте-Карло', linewidth=2, markersize=8)
    ax2.plot(sums, anal_values, 's-', label='Аналітичні', linewidth=2, markersize=6)

    ax2.set_xlabel('Сума на кубиках', fontsize=12)
    ax2.set_ylabel('Ймовірність (%)', fontsize=12)
    ax2.set_title('Розподіл ймовірностей сум двох кубиків', fontsize=14)
    ax2.legend()
    ax2.grid(True, alpha=0.3)
    ax2.set_xticks(sums)

    plt.tight_layout()
    plt.show()


def calculate_statistics(monte_carlo_probs, analytical_probs):
    """
    Обчислює статистичні показники для порівняння.

    Args:
        monte_carlo_probs: ймовірності з симуляції
        analytical_probs: теоретичні ймовірності

    Returns:
        dict: статистичні показники
    """
    differences = []
    for sum_value in range(2, 13):
        diff = abs(monte_carlo_probs[sum_value] - analytical_probs[sum_value])
        differences.append(diff)

    stats = {
        'mean_absolute_error': np.mean(differences),
        'max_absolute_error': np.max(differences),
        'min_absolute_error': np.min(differences),
        'std_deviation': np.std(differences)
    }

    return stats


def run_multiple_simulations(num_simulations=10, rolls_per_simulation=10000):
    """
    Виконує кілька симуляцій для аналізу стабільності результатів.

    Args:
        num_simulations: кількість симуляцій
        rolls_per_simulation: кількість кидків у кожній симуляції

    Returns:
        dict: усереднені результати
    """
    all_probabilities = defaultdict(list)

    for i in range(num_simulations):
        counts = monte_carlo_simulation(rolls_per_simulation)
        probs = calculate_probabilities(counts, rolls_per_simulation)

        for sum_value in range(2, 13):
            all_probabilities[sum_value].append(probs[sum_value])

    # Обчислюємо середні значення та стандартні відхилення
    averaged_probs = {}
    std_devs = {}

    for sum_value in range(2, 13):
        averaged_probs[sum_value] = np.mean(all_probabilities[sum_value])
        std_devs[sum_value] = np.std(all_probabilities[sum_value])

    return averaged_probs, std_devs


def main():
    """
    Головна функція програми.
    """
    print("=" * 80)
    print("СИМУЛЯЦІЯ КИДАННЯ ДВОХ КУБИКІВ МЕТОДОМ МОНТЕ-КАРЛО")
    print("=" * 80)

    # Отримуємо аналітичні ймовірності
    analytical_probs = analytical_probabilities()

    # Виконуємо симуляції з різною кількістю кидків
    test_rolls = [1000, 10000, 100000, 1000000]

    for num_rolls in test_rolls:
        print(f"\n{'=' * 60}")
        print(f"Симуляція з {num_rolls:,} кидків")
        print(f"{'=' * 60}")

        # Виконуємо симуляцію
        sum_counts = monte_carlo_simulation(num_rolls)
        monte_carlo_probs = calculate_probabilities(sum_counts, num_rolls)

        # Створюємо та виводимо таблицю
        table_data = create_comparison_table(monte_carlo_probs, analytical_probs)
        headers = ["Сума", "Монте-Карло", "Аналітичні", "Різниця"]
        print("\n" + tabulate(table_data, headers=headers, tablefmt="grid"))

        # Обчислюємо статистику
        stats = calculate_statistics(monte_carlo_probs, analytical_probs)
        print(f"\nСтатистика точності:")
        print(
            f"  Середня абсолютна похибка: {stats['mean_absolute_error']:.6f} ({stats['mean_absolute_error'] * 100:.4f}%)")
        print(f"  Максимальна похибка: {stats['max_absolute_error']:.6f} ({stats['max_absolute_error'] * 100:.4f}%)")
        print(f"  Мінімальна похибка: {stats['min_absolute_error']:.6f} ({stats['min_absolute_error'] * 100:.4f}%)")
        print(f"  Стандартне відхилення похибок: {stats['std_deviation']:.6f}")

    # Виконуємо фінальну симуляцію для візуалізації
    print(f"\n{'=' * 80}")
    print("ФІНАЛЬНА СИМУЛЯЦІЯ ДЛЯ ВІЗУАЛІЗАЦІЇ")
    print(f"{'=' * 80}")

    final_rolls = 1000000
    final_counts = monte_carlo_simulation(final_rolls)
    final_probs = calculate_probabilities(final_counts, final_rolls)

    # Візуалізуємо результати
    visualize_results(final_probs, analytical_probs, final_rolls)

    # Аналіз множинних симуляцій
    print(f"\n{'=' * 80}")
    print("АНАЛІЗ СТАБІЛЬНОСТІ (10 симуляцій по 100,000 кидків)")
    print(f"{'=' * 80}")

    averaged_probs, std_devs = run_multiple_simulations(10, 100000)

    print("\nУсереднені результати множинних симуляцій:")
    for sum_value in range(2, 13):
        avg_prob = averaged_probs[sum_value]
        std_dev = std_devs[sum_value]
        anal_prob = analytical_probs[sum_value]
        print(f"Сума {sum_value:2}: МК = {avg_prob:.4f} ± {std_dev:.4f}, "
              f"Аналітична = {anal_prob:.4f}, "
              f"Різниця = {abs(avg_prob - anal_prob):.4f}")


if __name__ == "__main__":
    main()