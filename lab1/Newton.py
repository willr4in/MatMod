import math
import numpy as np
import matplotlib.pyplot as plt

def f(theta_deg, M1, beta_deg, k):
    """Исходная функция"""
    theta = math.radians(theta_deg)
    beta = math.radians(beta_deg)
    return (math.sin(theta)**2 - 
            ((k+1)/2 * math.sin(theta) * math.sin(beta)) / math.cos(theta-beta) - 
            1/M1**2)

def df_analytic(theta_deg, M1, beta_deg, k):
    """Аналитическая первая производная"""
    theta = math.radians(theta_deg)
    beta = math.radians(beta_deg)
    
    A = (k + 1)/2 * math.sin(beta)
    
    # Производная sin²θ
    term1 = 2 * math.sin(theta) * math.cos(theta)
    
    # Производная сложной дроби
    numerator = (math.cos(theta) * math.cos(theta - beta) + 
                 math.sin(theta) * math.sin(theta - beta))
    denominator = math.cos(theta - beta)**2
    
    term2 = A * numerator / denominator
    
    return term1 - term2

def d2f_analytic(theta_deg, M1, beta_deg, k):
    """Аналитическая вторая производная"""
    theta = math.radians(theta_deg)
    beta = math.radians(beta_deg)
    
    A = (k + 1)/2 * math.sin(beta)
    
    # Производная 2sinθcosθ
    term1 = 2 * (math.cos(theta)**2 - math.sin(theta)**2)
    
    # Производная сложной дроби (вторая)
    B = (math.cos(theta) * math.cos(theta - beta) + 
         math.sin(theta) * math.sin(theta - beta))
    denominator = math.cos(theta - beta)**3
    
    term2 = 2 * A * B * math.sin(theta - beta) / denominator
    
    return term1 - term2

def check_global_convergence(M1, beta_deg, k):
    """
    Проверка глобальных условий сходимости метода Ньютона
    """
    print("АНАЛИЗ УСЛОВИЙ СХОДИМОСТИ МЕТОДА НЬЮТОНА")
    print("=" * 50)
    
    # Проверяем на всем интервале (0, 90) градусов
    test_points = [10, 20, 30, 40, 50, 60, 70, 80]
    
    # Проверка знакопостоянства первой производной
    df_signs = []
    for theta in test_points:
        df_val = df_analytic(theta, M1, beta_deg, k)
        df_signs.append(1 if df_val > 0 else -1 if df_val < 0 else 0)
        
    # Проверка знакопостоянства второй производной
    d2f_signs = []
    for theta in test_points:
        d2f_val = d2f_analytic(theta, M1, beta_deg, k)
        d2f_signs.append(1 if d2f_val > 0 else -1 if d2f_val < 0 else 0)
    
    print("\nЗнаки второй производной f''(θ) на интервале (0, 90)°:")
    for theta, sign in zip(test_points, d2f_signs):
        d2f_val = d2f_analytic(theta, M1, beta_deg, k)
        print(f"  θ = {theta}°: f''(θ) = {d2f_val:8.4f} {'+' if sign > 0 else '-' if sign < 0 else '0'}")
    
    if all(s == d2f_signs[0] for s in d2f_signs):
        print("f''(θ) сохраняет знак на всем интервале")
    else:
        print("f''(θ) МЕНЯЕТ ЗНАК на интервале - НАРУШЕНО ОСНОВНОЕ УСЛОВИЕ СХОДИМОСТИ")
    

def newton_method_simple(M1, beta_deg, k, x0=40.0, tol=1e-8, max_iter=1000):
    """
    Метод Ньютона для решения уравнения f(θ) = 0
    """
    print("\n" + "=" * 50)
    print("МЕТОД НЬЮТОНА ДЛЯ ОПРЕДЕЛЕНИЯ УГЛА КСУ")
    print("=" * 50)
    print(f"Параметры: M1 = {M1}, β = {beta_deg}°, k = {k}")
    print(f"Начальное приближение: x0 = {x0}°")
    print(f"Точность: {tol:.1e}")
    print(f"Максимальное число итераций: {max_iter}")
    print("-" * 50)
    
    x = x0
    iterations_data = []
    
    for i in range(max_iter):
        # Вычисляем функцию и производную
        fx = f(x, M1, beta_deg, k)
        dfx = df_analytic(x, M1, beta_deg, k)
        
        iterations_data.append({
            'iteration': i+1,
            'theta': x,
            'f_theta': fx,
            'df_theta': dfx
        })
        
        # Критерий остановки: малое значение функции
        if abs(fx) < tol:
            print(f"\nСХОДИМОСТЬ ДОСТИГНУТА!")
            print(f"Условие |f(θ)| < {tol:.1e} выполнено")
            return x, i+1, True, iterations_data
        
        # Проверка на нулевую производную
        if abs(dfx) < 1e-12:
            print("ОШИБКА: Производная слишком мала")
            return x, i+1, False, iterations_data
        
        # Шаг Ньютона
        x_new = x - fx / dfx
        x = x_new
    
    print("Достигнуто максимальное количество итераций")
    return x, max_iter, False, iterations_data

def plot_convergence(iterations_data, root):
    """
    Построение графиков сходимости метода Ньютона
    """
    if not iterations_data:
        return
    
    iterations = [data['iteration'] for data in iterations_data]
    theta_values = [data['theta'] for data in iterations_data]
    f_values = [abs(data['f_theta']) for data in iterations_data]
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
    
    # График 1: Сходимость значения theta к корню
    ax1.plot(iterations, theta_values, 'bo-', linewidth=2, markersize=4)
    ax1.axhline(y=root, color='r', linestyle='--', label=f'Корень: {root:.6f}°')
    ax1.set_xlabel('Номер итерации')
    ax1.set_ylabel('θ, градусы')
    ax1.set_title('Сходимость θ к корню')
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    
    # График 2: Уменьшение невязки |f(θ)|
    ax2.semilogy(iterations, f_values, 'ro-', linewidth=2, markersize=4)
    ax2.set_xlabel('Номер итерации')
    ax2.set_ylabel('|f(θ)| (лог. шкала)')
    ax2.set_title('Уменьшение невязки |f(θ)|')
    ax2.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.show()

# ОСНОВНАЯ ПРОГРАММА
if __name__ == "__main__":
    # Параметры задачи
    M1 = 2.0
    beta_deg = 10.0
    k = 1.4
    
    # 1. Анализ условий сходимости
    check_global_convergence(M1, beta_deg, k)
    
    x0 = 40
    
    # 2. Запуск метода Ньютона (даже если условия не выполнены)
    theta_c, iterations, success, iterations_data = newton_method_simple(M1, beta_deg, k, x0=x0)
        
    if success:
        print(f"Угол наклона КСУ: {theta_c:.8f}°")
        print(f"Угол наклона КСУ: {theta_c:.1f}° (округленно)")
        
        # Проверка точности
        final_error = abs(f(theta_c, M1, beta_deg, k))
        print(f"Точность решения: |f(θ)| = {final_error:.2e}")
        print(f"Количество итераций: {iterations}")
        
        plot_convergence(iterations_data, theta_c)
