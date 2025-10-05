import turtle
import math


def draw_branch(t, length, angle_left, angle_right, depth, max_depth):
    """
    Рекурсивно малює дерево Піфагора з гілками

    Args:
        t: об'єкт turtle
        length: довжина поточної гілки
        angle_left: кут для лівої гілки
        angle_right: кут для правої гілки
        depth: поточний рівень рекурсії
        max_depth: максимальний рівень рекурсії
    """
    if depth > max_depth or length < 2:
        return

    # Встановлюємо колір та товщину
    t.color("#8B4513")

    # Малюємо основну гілку (вертикально вгору)
    t.forward(length)

    # Зберігаємо позицію та кут
    pos = t.position()
    heading = t.heading()

    # Обчислюємо нову довжину (зменшення за Піфагором)
    new_length = length / math.sqrt(2)

    # Ліва гілка
    t.left(angle_left)
    draw_branch(t, new_length, angle_left, angle_right, depth + 1, max_depth)

    # Повертаємося до точки розгалуження
    t.penup()
    t.goto(pos)
    t.setheading(heading)
    t.pendown()

    # Права гілка
    t.right(angle_right)
    draw_branch(t, new_length, angle_left, angle_right, depth + 1, max_depth)

    # Повертаємося назад
    t.penup()
    t.goto(pos)
    t.setheading(heading)
    t.pendown()


def create_pythagoras_tree(recursion_level):
    """
    Створює візуалізацію дерева Піфагора з гілками

    Args:
        recursion_level: рівень рекурсії (глибина дерева)
    """
    # Налаштування вікна
    screen = turtle.Screen()
    screen.setup(width=1000, height=900)
    screen.bgcolor("#f5f5f0")
    screen.title(f"Дерево Піфагора - Рівень {recursion_level}")

    # Налаштування turtle
    t = turtle.Turtle()
    t.speed(0)
    t.hideturtle()
    t.left(90)  # Повертаємо вгору

    # Початкові параметри
    initial_length = 120
    start_x = 0
    start_y = -350

    # Переміщуємося до стартової позиції
    t.penup()
    t.goto(start_x, start_y)
    t.pendown()

    # Малюємо дерево (45° для обох сторін)
    draw_branch(t, initial_length, 45, 45, 0, recursion_level)

    # Виводимо інформацію
    t.penup()
    t.goto(0, -420)
    t.setheading(0)
    t.color("#8B4513")
    t.write(f"Дерево Піфагора | Рівень рекурсії: {recursion_level}",
            align="center", font=("Arial", 14, "bold"))

    # Інструкція
    t.goto(0, -450)
    t.write("Клацніть по вікну, щоб закрити",
            align="center", font=("Arial", 10, "normal"))
    print("✓ Малювання завершено. Закрийте вікно, щоб вийти.")

    screen.exitonclick()


def main():
    """
    Головна функція з інтерактивним меню
    """
    print("=" * 70)
    print(" " * 20 + "ДЕРЕВО ПІФАГОРА")
    print("=" * 70)
    print("\n🌳 Фрактальне дерево на основі теоремі Піфагора")
    print("   Кожна гілка розділяється на дві під кутом 45°\n")
    print("-" * 70)
    print("Рекомендовані рівні рекурсії:")
    print("  • 1-4   : Базова структура (швидко)")
    print("  • 5-8   : Оптимально (рекомендовано)")
    print("  • 9-12  : Дуже деталізовано (може бути повільно)")
    print("  • 13+   : Максимальна деталізація (дуже повільно)")
    print("-" * 70)

    while True:
        try:
            level = input("\n🌳 Введіть рівень рекурсії (1-15): ")
            level = int(level)

            if 1 <= level <= 15:
                print(f"\n✓ Створюємо дерево Піфагора з рівнем {level}...")
                print("  Зачекайте, йде малювання...\n")
                create_pythagoras_tree(level)
                break
            else:
                print("⚠️  Будь ласка, введіть число від 1 до 15")
        except ValueError:
            print("⚠️  Помилка! Введіть коректне число")
        except KeyboardInterrupt:
            print("\n\n👋 Програму завершено")
            break


if __name__ == "__main__":
    # main()
    print("=" * 70)
    print(" " * 20 + "ДЕРЕВО ПІФАГОРА")
    print("=" * 70)
    print("\n🌳 Фрактальне дерево на основі теоремі Піфагора")
    print("   Кожна гілка розділяється на дві під кутом 45°\n")
    print("-" * 70)
    print("Рівень рекурсії встановлено на 7 для демонстрації.\n")
    create_pythagoras_tree(recursion_level=7)