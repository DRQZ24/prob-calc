from math import comb, perm, factorial


def classic(total_outcomes: int, favorable_outcomes: int) -> float:
    if total_outcomes <= 0:
        raise ValueError("Количество всех возможных исходов должно быть больше 0.")
    if favorable_outcomes < 0:
        raise ValueError("Количество благоприятных исходов не может быть отрицательным.")
    if favorable_outcomes > total_outcomes:
        raise ValueError("Количество благоприятных исходов не может превышать общее количество исходов.")
    return (favorable_outcomes / total_outcomes) * 100

def opposite(prob_opposite: float) -> float:
    if not (0 <= prob_opposite <= 1):
        raise ValueError("Вероятность должна быть в диапазоне от 0 до 1.")
    return (1.0 - prob_opposite) * 100

def combinatorics_displacement(n: int) -> int:
    if n < 0:
        raise ValueError("Количество элементов не может быть отрицательным.")
    return factorial(n)

def combinatorics_placement(n: int, k: int) -> int:
    if n < 0 or k < 0:
        raise ValueError("Параметры n и k не могут быть отрицательными.")
    if k > n:
        raise ValueError("Размер выборки k не может быть больше общего количества элементов n.")
    return perm(n, k)


def combinatorics_combination(n: int, k: int) -> int:
    if n < 0 or k < 0:
        raise ValueError("Параметры n и k не могут быть отрицательными.")
    if k > n:
        raise ValueError("Размер выборки k не может быть больше общего количества элементов n.")
    return comb(n, k)


class ConsoleInterface:
    
    def run(self):
        while True:
            print("\nВыберите тип расчета:")
            print("--- Вероятность ---")
            print("1. Известно число благоприятных и общее число исходов")
            print("2. Известна вероятность 'плохого' исхода")
            print("--- Комбинаторика ---")
            print("3. Перестановки (число способов упорядочить все элементы)")
            print("4. Размещения (выборка элементов, когда важен их порядок)")
            print("5. Сочетания (выборка элементов, когда порядок не имеет значения)")
            print("q - Выход")

            choice = input("Введите номер (1-5 или q для выхода): ").strip().lower()

            if choice == "q":
                print("Программа завершена.")
                break
            elif choice == "1":
                self.classic_calculation()
            elif choice == "2":
                self.opposite_calculation()
            elif choice == "3":
                self.combinatorics_displacement_calculation()
            elif choice == "4":
                self.combinatorics_placement_calculation()
            elif choice == "5":
                self.combinatorics_combination_calculation()
            else:
                print("Неверный выбор. Попробуйте снова.")

    def classic_calculation(self):
        try:
            total = int(input("Введите количество всех возможных исходов: "))
            favorable = int(input("Введите количество подходящих исходов: "))
            
            probability = classic(total, favorable)
            print(f"Вероятность равна: {probability:.2f}%")
        except ValueError as e:
            print(f"Ошибка: {e}")

    def opposite_calculation(self):
        try:
            prob_opposite = float(input("Введите вероятность неблагоприятного события (от 0 до 1): "))
            
            probability = opposite(prob_opposite)
            print(f"Вероятность равна: {probability:.2f}%")
        except ValueError as e:
            print(f"Ошибка: {e}")

    def combinatorics_displacement_calculation(self):
        try:
            elements = int(input("Введите количество элементов: "))

            combinations = combinatorics_displacement(elements)
            print(f"Количество комбинаций: {combinations}")
        except ValueError as e:
            print(f"Ошибка: {e}")
    
    def combinatorics_placement_calculation(self):
        try:
            elements = int(input("Введите количество элементов (n): "))
            selection = int(input("Введите количество выборок из элементов (k): "))

            combinations = combinatorics_placement(elements, selection)
            print(f"Количество комбинаций: {combinations}")
        except ValueError as e:
            print(f"Ошибка: {e}")

    def combinatorics_combination_calculation(self):
        try:
            elements = int(input("Введите количество элементов (n): "))
            selection = int(input("Введите количество выборок из элементов (k): "))

            combinations = combinatorics_combination(elements, selection)
            print(f"Количество комбинаций: {combinations}")
        except ValueError as e:
            print(f"Ошибка: {e}")

if __name__ == "__main__":
    app = ConsoleInterface()
    app.run()