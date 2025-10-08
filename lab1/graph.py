import matplotlib.pyplot as plt
import numpy as np
import math

def f(theta_deg, M1, beta_deg, k):
    theta = math.radians(theta_deg)
    beta = math.radians(beta_deg)
    return (math.sin(theta)**2 - 
            ((k+1)/2 * math.sin(theta) * math.sin(beta)) / math.cos(theta-beta) - 
            1/M1**2)

# Параметры
M1, beta_deg, k = 2.0, 10.0, 1.4

# Строим график
theta_range = np.linspace(0, 90, 500)
f_values = [f(theta, M1, beta_deg, k) for theta in theta_range]

# Находим точку пересечения с осью X
root = None
for i in range(len(f_values) - 1):
    if f_values[i] * f_values[i + 1] <= 0:
        root = (theta_range[i] + theta_range[i + 1]) / 2
        break

plt.figure(figsize=(10, 6))
plt.plot(theta_range, f_values, 'b-', linewidth=2, label='f(θ_c)')
plt.axhline(y=0, color='k', linestyle='--', alpha=0.7)
plt.grid(True, alpha=0.3)

# Отмечаем точку пересечения
if root is not None:
    plt.plot(root, 0, 'ro', markersize=8, label=f'Корень: {root:.2f}°')
    plt.axvline(x=root, color='red', linestyle=':', alpha=0.5)

plt.xlabel('θ_c (градусы)')
plt.ylabel('f(θ_c)')
plt.title('График функции f(θ_c) для определения корня')
plt.legend()
plt.show()

if root is not None:
    print(f"Найден корень: θ_c = {root:.2f}°")
    print(f"Проверка: f({root:.2f}°) = {f(root, M1, beta_deg, k):.6f}")
else:
    print("Корень не найден на интервале [30°, 50°]")