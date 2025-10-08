import math

def calculate_final_parameters(M1, beta_deg, theta_c_deg, P1, T1, k=1.4, R=287):
    """
    Расчет конечных параметров за скачком
    """
    beta = math.radians(beta_deg)
    theta_c = math.radians(theta_c_deg)
    
    # Параметры перед скачком
    a1 = math.sqrt(k * R * T1)
    V1 = M1 * a1
    rho1 = P1 / (R * T1)
    
    # Расчет u1
    numerator = math.sin(theta_c - beta) * math.cos(theta_c)
    denominator = math.sin(theta_c) * math.cos(theta_c - beta)
    u1 = 1 - numerator / denominator
    
    # Плотность за скачком
    rho2 = rho1 / (1 - u1)
    
    # Скорости перед скачком
    v1_y = V1 * math.sin(beta)  # нормальная составляющая
    v1_x = V1 * math.cos(beta)  # тангенциальная составляющая
    
    # Давление за скачком
    P2 = P1 + rho1 * u1 * v1_y**2
    
    # Температура за скачком
    T2 = P2 / (rho2 * R)
    
    # Скорости за скачком
    # Тангенциальная составляющая сохраняется: v2_x = v1_x
    v2_x = v1_x
    
    # Нормальная составляющая из уравнения неразрывности
    v2_y = (rho1 / rho2) * v1_y
    
    # Полная скорость за скачком
    V2 = math.sqrt(v2_x**2 + v2_y**2)
    
    # Число Маха за скачком
    a2 = math.sqrt(k * R * T2)
    M2 = V2 / a2
    
    # Режим течения
    if M2 > 1:
        regime = "сверхзвуковой"
    elif M2 < 1:
        regime = "дозвуковой"
    else:
        regime = "звуковой"
    
    return M2, P2, T2, rho2, regime, V2, a2, v2_x, v2_y

# РАСЧЕТ ДЛЯ НАШИХ ПАРАМЕТРОВ
M1 = 2.0
beta_deg = 10.0
theta_c_deg = 39.31
P1 = 90000
T1 = 300

print("РАСЧЕТ ПАРАМЕТРОВ ЗА КОСЫМ СКАЧКОМ УПЛОТНЕНИЯ")
print("=" * 50)
print(f"Исходные параметры:")
print(f"  M1 = {M1}")
print(f"  β = {beta_deg}°")
print(f"  θ = {theta_c_deg}°")
print(f"  P1 = {P1} Па")
print(f"  T1 = {T1} К")
print()

# Расчет
M2, P2, T2, rho2, regime, V2, a2, v2_x, v2_y = calculate_final_parameters(M1, beta_deg, theta_c_deg, P1, T1)

print("РЕЗУЛЬТАТЫ РАСЧЕТА:")
print("=" * 50)
print(f"Число Маха за скачком: M2 = {M2:.3f}")
print(f"Давление за скачком: P2 = {P2:.0f} Па")
print(f"Температура за скачком: T2 = {T2:.1f} К")
print(f"Плотность за скачком: ρ2 = {rho2:.4f} кг/м³")   
# print(f"Скорость за скачком: V2 = {V2:.2f} м/с")
# print(f"  - тангенциальная составляющая: v2,x = {v2_x:.2f} м/с")
# print(f"  - нормальная составляющая: v2,y = {v2_y:.2f} м/с")
# print(f"Скорость звука за скачком: a2 = {a2:.2f} м/с")
print()
print(f"Режим течения после КСУ: {regime}")
print(f"Обоснование: M2 = V2/a2 = {V2:.2f}/{a2:.2f} = {M2:.3f} {'>' if M2 > 1 else '<'} 1")