import math
import time
import timeit
import numpy as np

def f(theta_deg, M1, beta_deg, k):
    """Исходная функция для угла косого скачка уплотнения"""
    theta = math.radians(theta_deg)
    beta = math.radians(beta_deg)
    return (math.sin(theta)**2 - 
            ((k+1)/2 * math.sin(theta) * math.sin(beta)) / math.cos(theta-beta) - 
            1/M1**2)

def df_analytic(theta_deg, M1, beta_deg, k):
    """Аналитическая первая производная для метода Ньютона"""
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

def newton_method_timed(M1, beta_deg, k, x0=40.0, tol=1e-8, max_iter=1000):
    """
    Метод Ньютона с измерением времени
    """
    start_time = time.time()
    start_process_time = time.process_time()
    
    x = x0
    iterations = 0
    
    for i in range(max_iter):
        # Вычисляем функцию и производную
        fx = f(x, M1, beta_deg, k)
        dfx = df_analytic(x, M1, beta_deg, k)
        
        iterations = i + 1
        
        # Критерий остановки: малое значение функции
        if abs(fx) < tol:
            break
        
        # Проверка на нулевую производную
        if abs(dfx) < 1e-12:
            break
        
        # Шаг Ньютона
        x_new = x - fx / dfx
        x = x_new
    
    end_time = time.time()
    end_process_time = time.process_time()
    
    real_time = end_time - start_time
    process_time = end_process_time - start_process_time
    
    return x, iterations, real_time, process_time

def bisection_method_timed(a, b, M1, beta_deg, k, epsilon=1e-8, max_iterations=100):
    """
    Метод половинного деления с измерением времени
    """
    start_time = time.time()
    start_process_time = time.process_time()
    
    fa = f(a, M1, beta_deg, k)
    fb = f(b, M1, beta_deg, k)
    
    iteration = 0
    
    for i in range(max_iterations):
        iteration += 1
        c = (a + b) / 2
        fc = f(c, M1, beta_deg, k)
        
        # Критерии остановки
        if abs(fc) < epsilon:
            break
        if (b - a) < epsilon:
            break
        
        # Выбор нового интервала
        if fa * fc < 0:
            b = c
            fb = fc
        else:
            a = c
            fa = fc
    
    end_time = time.time()
    end_process_time = time.process_time()
    
    real_time = end_time - start_time
    process_time = end_process_time - start_process_time
    
    return c, iteration, real_time, process_time

def find_root_interval(a, b, M1, beta_deg, k, num_points=100):
    """
    Находит интервал, содержащий корень
    """
    theta_points = [a + i * (b - a) / (num_points - 1) for i in range(num_points)]
    f_points = [f(theta, M1, beta_deg, k) for theta in theta_points]
    
    # Ищем интервалы смены знака
    for i in range(len(f_points) - 1):
        if f_points[i] * f_points[i + 1] <= 0:
            left = theta_points[i]
            right = theta_points[i + 1]
            return (left, right)
    
    return None

def compare_methods():
    """
    Сравнивает метод Ньютона и метод половинного деления
    """
    # Параметры задачи
    M1 = 2.0
    beta_deg = 10.0
    k = 1.4
    tolerance = 1e-8
    
    print("СРАВНЕНИЕ МЕТОДОВ РЕШЕНИЯ УРАВНЕНИЯ ДЛЯ УГЛА КСУ")
    print("=" * 80)
    print(f"Параметры: M₁ = {M1}, β = {beta_deg}°, k = {k}")
    print(f"Точность: {tolerance:.1e}")
    print("=" * 80)
    
    # Находим интервал для метода половинного деления
    root_interval = find_root_interval(0, 90, M1, beta_deg, k)
    if not root_interval:
        print("Ошибка: Не удалось найти интервал с корнем")
        return
    
    a, b = root_interval
    
    # Запускаем метод Ньютона
    newton_root, newton_iter, newton_real, newton_process = newton_method_timed(
        M1, beta_deg, k, x0=40.0, tol=tolerance
    )
    
    # Запускаем метод половинного деления
    bisection_root, bisection_iter, bisection_real, bisection_process = bisection_method_timed(
        a, b, M1, beta_deg, k, epsilon=tolerance
    )
    
    # Вычисляем ошибки
    newton_error = abs(f(newton_root, M1, beta_deg, k))
    bisection_error = abs(f(bisection_root, M1, beta_deg, k))
    
    # Выводим таблицу сравнения
    print("\n" + "=" * 100)
    print("ТАБЛИЦА СРАВНЕНИЯ МЕТОДОВ")
    print("=" * 100)
    print(f"{'Параметр':<25} {'Метод Ньютона':<20} {'Метод половинного деления':<25} {'Единицы измерения':<20}")
    print("-" * 100)
    
    print(f"{'Найденный корень':<25} {newton_root:<20.8f} {bisection_root:<25.8f} {'градусы':<20}")
    print(f"{'Значение f(θ) в корне':<25} {f(newton_root, M1, beta_deg, k):<20.2e} {f(bisection_root, M1, beta_deg, k):<25.2e} {'-':<20}")
    print(f"{'Абсолютная ошибка':<25} {newton_error:<20.2e} {bisection_error:<25.2e} {'-':<20}")
    print(f"{'Количество итераций':<25} {newton_iter:<20} {bisection_iter:<25} {'-':<20}")
    print(f"{'Реальное время':<25} {newton_real:<20.6f} {bisection_real:<25.6f} {'секунды':<20}")
    print(f"{'Процессорное время':<25} {newton_process:<20.6f} {bisection_process:<25.6f} {'секунды':<20}")
    
    # Сравниваем эффективность
    print("\n" + "=" * 80)
    print("АНАЛИЗ ЭФФЕКТИВНОСТИ")
    print("=" * 80)
    
    # По количеству итераций
    if newton_iter < bisection_iter:
        iter_ratio = bisection_iter / newton_iter
        print(f"Метод Ньютона быстрее по итерациям в {iter_ratio:.2f} раз")
    else:
        iter_ratio = newton_iter / bisection_iter
        print(f"Метод половинного деления быстрее по итерациям в {iter_ratio:.2f} раз")
    
    # По реальному времени
    if newton_real < bisection_real:
        time_ratio = bisection_real / newton_real
        print(f"Метод Ньютона быстрее по реальному времени в {time_ratio:.2f} раз")
    else:
        time_ratio = newton_real / bisection_real
        print(f"Метод половинного деления быстрее по реальному времени в {time_ratio:.2f} раз")
    
    # По процессорному времени
    if newton_process < bisection_process:
        proc_ratio = bisection_process / newton_process
        print(f"Метод Ньютона эффективнее по процессорному времени в {proc_ratio:.2f} раз")
    else:
        proc_ratio = newton_process / bisection_process
        print(f"Метод половинного деления эффективнее по процессорному времени в {proc_ratio:.2f} раз")
    
    print("\n" + "=" * 80)
    print("ПРИМЕЧАНИЯ О ВРЕМЕНИ:")
    print("- Реальное время (wall time): полное время выполнения от начала до конца")
    print("- Процессорное время (CPU time): время, затраченное непосредственно на вычисления")
    print("=" * 80)

# Дополнительная функция для многократных измерений (уточнение времени)
def timeit_comparison():
    """
    Точное измерение времени с использованием timeit
    """
    M1 = 2.0
    beta_deg = 10.0
    k = 1.4
    
    # Находим интервал для метода половинного деления
    root_interval = find_root_interval(0, 90, M1, beta_deg, k)
    a, b = root_interval
    
    # Функции для timeit
    def run_newton():
        return newton_method_timed(M1, beta_deg, k)
    
    def run_bisection():
        return bisection_method_timed(a, b, M1, beta_deg, k)
    
    # Измеряем время выполнения (по 10 запусков)
    newton_times = timeit.repeat(run_newton, number=1, repeat=10)
    bisection_times = timeit.repeat(run_bisection, number=1, repeat=10)
    
    print("\n" + "=" * 60)
    print("ТОЧНОЕ ИЗМЕРЕНИЕ ВРЕМЕНИ (10 запусков)")
    print("=" * 60)
    print(f"Метод Ньютона: среднее время = {np.mean(newton_times):.6f} ± {np.std(newton_times):.6f} сек")
    print(f"Метод половинного деления: среднее время = {np.mean(bisection_times):.6f} ± {np.std(bisection_times):.6f} сек")

if __name__ == "__main__":
    compare_methods()