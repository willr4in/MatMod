import numpy as np
import matplotlib.pyplot as plt

def f(x):
    """Исходная функция: x^3 - 3x^2 + 9x - 8 = 0"""
    return x**3 - 3*x**2 + 9*x - 8

def f_derivative(x):
    """Производная функции: 3x^2 - 6x + 9"""
    return 3*x**2 - 6*x + 9

def check_single_root(a, b):
    """
    Проверка существования единственного корня на отрезке [a, b]
    """
    print("ПРОВЕРКА СУЩЕСТВОВАНИЯ ЕДИНСТВЕННОГО КОРНЯ")
    print("=" * 50)
    
    # 1. Проверка непрерывности
    print("1. Проверка непрерывности:")
    print("   Функция f(x) = x³ - 3x² + 9x - 8 - полиномиальная")
    print("   Непрерывна на всей числовой прямой")
    
    # 2. Проверка условия f(a)*f(b) < 0
    print("\n2. Проверка условия f(a)*f(b) < 0:")
    fa, fb = f(a), f(b)
    print(f"   f({a}) = {fa:.6f}")
    print(f"   f({b}) = {fb:.6f}")
    print(f"   f({a}) * f({b}) = {fa * fb:.6f}")
    
    if fa * fb < 0:
        print("   Условие f(a)*f(b) < 0 выполняется")
        print("   На отрезке существует хотя бы один корень")
        root_exists = True
    else:
        print("   Условие f(a)*f(b) < 0 НЕ выполняется")
        print("   Не гарантировано существование корня на отрезке")
        root_exists = False
        return False
    
    # 3. Проверка монотонности (единственность корня) - УПРОЩЕННЫЙ СПОСОБ
    print("\n3. Проверка единственности корня:")
    
    print("   Производная: f'(x) = 3x² - 6x + 9")
    
    # ПРОСТАЯ ПРОВЕРКА ЗНАКА ПРОИЗВОДНОЙ
    print("   Проверяем знак производной на отрезке:")
    
    # Берем несколько точек на отрезке
    test_points = [a, (a+b)/2, b]
    all_positive = True
    
    for x in test_points:
        deriv_value = f_derivative(x)
        sign = ">" if deriv_value > 0 else "<" if deriv_value < 0 else "="
        print(f"   f'({x:.1f}) = {deriv_value:.1f} {sign} 0")
        if deriv_value <= 0:
            all_positive = False
    
    if all_positive:
        print("   f'(x) > 0 на всем отрезке [a,b]")
        print("   Функция строго возрастает")
        print("   Корень ЕДИНСТВЕННЫЙ")
        single_root = True
    else:
        print("   f'(x) меняет знак на отрезке")
        print("   Функция не монотонна")
        print("   Может существовать несколько корней")
        single_root = False
    
    return root_exists and single_root

def bisection_method(a, b, epsilon=1e-6, max_iterations=100):
    """
    Реализация метода половинного деления
    """
    print("\n" + "=" * 60)
    print("РЕАЛИЗАЦИЯ МЕТОДА ПОЛОВИННОГО ДЕЛЕНИЯ")
    print("=" * 60)
    
    # Проверка корректности входных данных
    if a >= b:
        raise ValueError("Некорректный интервал: a должно быть меньше b")
    
    fa, fb = f(a), f(b)
    
    if fa * fb >= 0:
        raise ValueError(f"На отрезке [{a}, {b}] нет корня или несколько корней")
    
    print(f"Начальный интервал: [{a}, {b}]")
    print(f"Точность: {epsilon}")
    print(f"Максимальное число итераций: {max_iterations}")
    # print("\n{:^8} {:^12} {:^12} {:^12} {:^15} {:^10}".format(
    #     "Итер.", "a", "b", "c", "f(c)", "|b-a|"))
    # print("-" * 80)
    
    iteration = 0
    history = []
    
    for i in range(max_iterations):
        iteration += 1
        c = (a + b) / 2
        fc = f(c)
        interval_width = b - a
        
        history.append({
            'iteration': iteration,
            'a': a, 'b': b, 'c': c,
            'f(c)': fc, 'width': interval_width
        })
        
        # print(f"{iteration:^8} {a:^12.8f} {b:^12.8f} {c:^12.8f} {fc:^15.2e} {interval_width:^10.2e}")
        
        # Критерии остановки
        if abs(fc) < epsilon:
            print(f"\nДостигнута точность по функции: |f(c)| < {epsilon}")
            break
        if interval_width < epsilon:
            print(f"\nДостигнута точность по аргументу: |b-a| < {epsilon}")
            break
        
        # Выбор нового интервала
        if fa * fc < 0:
            b = c
            fb = fc
        else:
            a = c
            fa = fc
    else:
        print(f"\n Достигнуто максимальное количество итераций ({max_iterations})")
    
    return c, iteration, history

def plot_results(a, b, root, history):
    """
    Построение графиков функции и сходимости
    """
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
    
    # График 1: Функция и корень
    x_plot = np.linspace(a - 0.2, b + 0.2, 1000)
    y_plot = f(x_plot)
    
    ax1.plot(x_plot, y_plot, 'b-', linewidth=2, label='f(x) = x³ - 3x² + 9x - 8')
    ax1.axhline(y=0, color='k', linestyle='--', alpha=0.5)
    ax1.axvline(x=root, color='r', linestyle='--', alpha=0.7, label=f'Корень: x ≈ {root:.6f}')
    ax1.plot(root, f(root), 'ro', markersize=8)
    ax1.set_xlabel('x')
    ax1.set_ylabel('f(x)')
    ax1.set_title('График функции и найденный корень')
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    
    # График 2: Сходимость
    iterations = [h['iteration'] for h in history]
    errors = [abs(h['f(c)']) for h in history]
    widths = [h['width'] for h in history]
    
    ax2.semilogy(iterations, errors, 'bo-', linewidth=2, markersize=6, label='|f(c)|')
    ax2.semilogy(iterations, widths, 'ro-', linewidth=2, markersize=6, label='|b-a|')
    ax2.set_xlabel('Номер итерации')
    ax2.set_ylabel('Значение (лог. шкала)')
    ax2.set_title('Сходимость метода половинного деления')
    ax2.legend()
    ax2.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.show()

# ОСНОВНАЯ ПРОГРАММА
if __name__ == "__main__":
    # Параметры
    a, b = 0.0, 3.0
    epsilon = 1e-6
    max_iterations = 100
    
    print("МЕТОД ПОЛОВИННОГО ДЕЛЕНИЯ")
    print("Уравнение: x³ - 3x² + 9x - 8 = 0")
    print(f"Отрезок: [{a}, {b}]")
    print("=" * 60)
    
    try:
        # 1. Проверка существования единственного корня
        single_root_exists = check_single_root(a, b)
        
        if not single_root_exists:
            print("\n НЕ ВЫПОЛНЕНЫ УСЛОВИЯ ПРИМЕНИМОСТИ МЕТОДА")
            print("Метод половинного деления не может быть применен")
            exit()
        
        # 2. Применение метода половинного деления
        root, iterations, history = bisection_method(a, b, epsilon, max_iterations)
        
        print(f"Найденный корень: x = {root:.10f}")
        print(f"Значение функции в корне: f(x) = {f(root):.2e}")
        print(f"Количество итераций: {iterations}")
        print(f"Проверка: f({root:.8f}) = {f(root):.10f}")
        
        # 3. Графики
        plot_results(a, b, root, history)
        
    except Exception as e:
        print(f"\n ОШИБКА: {e}")