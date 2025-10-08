import math
import numpy as np
import matplotlib.pyplot as plt

def f(theta_deg, M1, beta_deg, k):
    """Исходная функция для угла косого скачка уплотнения"""
    theta = math.radians(theta_deg)
    beta = math.radians(beta_deg)
    return (math.sin(theta)**2 - 
            ((k+1)/2 * math.sin(theta) * math.sin(beta)) / math.cos(theta-beta) - 
            1/M1**2)

def check_single_root(a, b, M1, beta_deg, k):
    """
    Проверка существования единственного корня на отрезке [a, b]
    """
    print("ПРОВЕРКА СУЩЕСТВОВАНИЯ ЕДИНСТВЕННОГО КОРНЯ")
    print("=" * 50)
    
    # 1. Проверка непрерывности
    print("1. Проверка непрерывности:")
    print("   Функция f(θ) непрерывна на (0, 90)° как композиция тригонометрических функций")
    
    # Проверяем особые точки (где cos(θ-β) = 0)
    beta_rad = math.radians(beta_deg)
    critical_theta = math.degrees(beta_rad + math.pi/2)
    print(f"   Особые точки: cos(θ-β) = 0 при θ = {critical_theta:.1f}°")
    
    if a <= critical_theta <= b:
        print(f"  ВНИМАНИЕ: Особенная точка {critical_theta:.1f}° внутри отрезка!")
        print("   Функция может иметь разрыв")
        return False
    else:
        print("   Особенных точек на отрезке нет")
        print("   Функция непрерывна на [a,b]")
    
    # 2. Проверка условия f(a)*f(b) < 0
    print("\n2. Проверка условия f(a)*f(b) < 0:")
    fa = f(a, M1, beta_deg, k)
    fb = f(b, M1, beta_deg, k)
    print(f"   f({a}°) = {fa:.6f}")
    print(f"   f({b}°) = {fb:.6f}")
    print(f"   f({a}°) * f({b}°) = {fa * fb:.6f}")
    
    if fa * fb < 0:
        print("   Условие f(a)*f(b) < 0 выполняется")
        print("   На отрезке существует хотя бы один корень")
        root_exists = True
    else:
        print("   Условие f(a)*f(b) < 0 НЕ выполняется")
        print("   Не гарантировано существование корня на отрезке")
        root_exists = False
        return False
    
    # 3. Проверка монотонности (единственность корня)
    print("\n3. Проверка единственности корня:")
    print("   Проверяем монотонность функции на отрезке:")

    # Разбиваем отрезок на точки и проверяем поведение функции
    test_points = np.linspace(a, b, 20)
    f_values = [f(theta, M1, beta_deg, k) for theta in test_points]

    print("   Значения функции на отрезке:")
    sign_changes = 0
    for i, (theta, f_val) in enumerate(zip(test_points, f_values)):
        if i > 0 and f_values[i-1] * f_val <= 0:
            sign_changes += 1
        print(f"     θ = {theta:5.1f}°: f(θ) = {f_val:8.4f}")

    if sign_changes == 1:
        print(f"   Найден ровно один интервал смены знака")
        print("   Корень ЕДИНСТВЕННЫЙ")
        single_root = True
    elif sign_changes == 0:
        print("   Не найдено смен знака (проверьте границы интервала)")
        single_root = False
    else:
        print(f"   Найдено {sign_changes} интервалов смены знака")
        print("   Может существовать несколько корней")
        single_root = False

    return root_exists and single_root

def find_root_interval(a, b, M1, beta_deg, k, num_points=100):
    """
    Находит интервал, содержащий корень, на всем отрезке [a,b]
    """
    print("\nПОИСК ИНТЕРВАЛА С КОРНЕМ НА ВСЕМ ОТРЕЗКЕ [0, 90]°:")
    print("-" * 50)
    
    theta_points = np.linspace(a, b, num_points)
    f_points = [f(theta, M1, beta_deg, k) for theta in theta_points]
    
    # Ищем интервалы смены знака
    root_intervals = []
    for i in range(len(f_points) - 1):
        if f_points[i] * f_points[i + 1] <= 0:
            left = theta_points[i]
            right = theta_points[i + 1]
            root_intervals.append((left, right))
            print(f"Найден интервал с корнем: [{left:.2f}°, {right:.2f}°]")
            print(f"  f({left:.2f}°) = {f_points[i]:.6f}")
            print(f"  f({right:.2f}°) = {f_points[i+1]:.6f}")
            return root_intervals
    
    return root_intervals

def bisection_method(a, b, M1, beta_deg, k, epsilon=1e-8, max_iterations=100):
    """
    Реализация метода половинного деления
    """
    print("\n" + "=" * 60)
    print("МЕТОД ПОЛОВИННОГО ДЕЛЕНИЯ")
    print("=" * 60)
    
    # Проверка корректности входных данных
    if a >= b:
        raise ValueError("Некорректный интервал: a должно быть меньше b")
    
    fa = f(a, M1, beta_deg, k)
    fb = f(b, M1, beta_deg, k)
    
    if fa * fb >= 0:
        raise ValueError(f"На отрезке [{a}, {b}] нет корня или несколько корней")
    
    print(f"Начальный интервал: [{a:.1f}°, {b:.1f}°]")
    print(f"f(a) = {fa:.6f}, f(b) = {fb:.6f}")
    print(f"Точность: {epsilon}")
    # print("\n{:^8} {:^12} {:^12} {:^12} {:^15} {:^10}".format(
    #     "Итер.", "a", "b", "c", "f(c)", "|b-a|"))
    # print("-" * 80)
    
    iteration = 0
    history = []
    
    for i in range(max_iterations):
        iteration += 1
        c = (a + b) / 2
        fc = f(c, M1, beta_deg, k)
        interval_width = b - a
        
        history.append({
            'iteration': iteration,
            'a': a, 'b': b, 'c': c,
            'f(c)': fc, 'width': interval_width
        })
        
        # print(f"{iteration:^8} {a:^12.6f} {b:^12.6f} {c:^12.6f} {fc:^15.2e} {interval_width:^10.2e}")
        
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
        print(f"\nДостигнуто максимальное количество итераций ({max_iterations})")
    
    return c, iteration, history

def plot_results(a, b, root, history, M1, beta_deg, k):
    """
    Построение графиков функции и сходимости
    """
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
    
    # График 1: Функция на всем отрезке [0, 90]
    theta_plot = np.linspace(0, 90, 1000)
    f_plot = [f(theta, M1, beta_deg, k) for theta in theta_plot]
    
    ax1.plot(theta_plot, f_plot, 'b-', linewidth=2, label=f'f(θ)')
    ax1.axhline(y=0, color='k', linestyle='--', alpha=0.5)
    ax1.axvline(x=root, color='r', linestyle='--', alpha=0.7, label=f'Корень: θ ≈ {root:.2f}°')
    ax1.plot(root, f(root, M1, beta_deg, k), 'ro', markersize=8)
    
    # Показываем найденный интервал
    if history:
        initial_a, initial_b = history[0]['a'], history[0]['b']
        ax1.axvline(x=initial_a, color='g', linestyle=':', alpha=0.5, label=f'Интервал поиска')
        ax1.axvline(x=initial_b, color='g', linestyle=':', alpha=0.5)
        ax1.fill_betweenx([min(f_plot), max(f_plot)], initial_a, initial_b, alpha=0.1, color='green')
    
    ax1.set_xlabel('θ, градусы')
    ax1.set_ylabel('f(θ)')
    ax1.set_title(f'Функция f(θ) на отрезке [0, 90]°\nM₁ = {M1}, β = {beta_deg}°, k = {k}')
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    
    # График 2: Сходимость
    if len(history) > 1:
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
    # Параметры задачи
    M1 = 2.0
    beta_deg = 10.0
    k = 1.4
    
    # Работаем на всем заданном отрезке [0, 90] градусов
    full_a, full_b = 0.0, 90.0
    epsilon = 1e-8
    
    print("МЕТОД ПОЛОВИННОГО ДЕЛЕНИЯ ДЛЯ ОПРЕДЕЛЕНИЯ УГЛА КСУ")
    print("=" * 60)
    print(f"Параметры: M₁ = {M1}, β = {beta_deg}°, k = {k}")
    print(f"Полный отрезок поиска: [{full_a}°, {full_b}°]")
    print("=" * 60)
    
    try:
        # 1. Сначала находим интервал с корнем на всем отрезке [0, 90]
        root_intervals = find_root_interval(full_a, full_b, M1, beta_deg, k)
        
        if not root_intervals:
            print("Корней на отрезке [0, 90]° не найдено")
            exit()
        
        # Берем первый найденный интервал с корнем
        search_a, search_b = root_intervals[0]
        print(f"\nИнтервал: [{search_a:.2f}°, {search_b:.2f}°]")
        
        # 2. Проверяем условия для выбранного интервала
        single_root_exists = check_single_root(search_a, search_b, M1, beta_deg, k)
        
        # 3. Применяем метод половинного деления
        theta_c, iterations, history = bisection_method(search_a, search_b, M1, beta_deg, k, epsilon)
        
        print(f"Найденный угол КСУ: θ = {theta_c:.1f}°")
        print(f"Значение функции в корне: f(θ) = {f(theta_c, M1, beta_deg, k):.2e}")
        print(f"Количество итераций: {iterations}")
        
        # 5. Графики
        plot_results(full_a, full_b, theta_c, history, M1, beta_deg, k)
        
    except Exception as e:
        print(f"\nОШИБКА: {e}")