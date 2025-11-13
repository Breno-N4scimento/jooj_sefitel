import numpy as np
import matplotlib.pyplot as plt

#constantesfísicas
g = 10  # gravidade

# Entrada do usuário
m = float(input("massa do corpo (kg): "))
L = float(input("comprimento do fio (m): "))
theta0_deg = float(input("angulo inicial (graus): "))

#convert
theta0 = np.radians(theta0_deg)

#tempo de simulação
t_max = 10  # segundos
dt = 0.01
t = np.arange(0, t_max, dt)

#vetores de estado
theta = np.zeros_like(t)
omega = np.zeros_like(t)

#condições iniciais
theta[0] = theta0
omega[0] = 0.0

# Integração numérica (Método de Euler)
for i in range(1, len(t)):
    alpha = -(g / L) * np.sin(theta[i-1])  # aceleração angular
    omega[i] = omega[i-1] + alpha * dt
    theta[i] = theta[i-1] + omega[i] * dt

# Cálculos físicos relevantes
T = 2 * np.pi * np.sqrt(L / g)  # período aproximado
E = 0.5 * m * (L * omega)**2 + m * g * L * (1 - np.cos(theta))  # energia total
E_media = np.mean(E)
omega_max = np.max(np.abs(omega))

# Resultados
print("\n=== Resultados do Pêndulo Simples ===")
print(f"Período teórico: {T:.2f} s")
print(f"Velocidade angular máxima: {omega_max:.3f} rad/s")
print(f"Conservação média de energia: {E_media:.3f} J")
print(f"Amplitude inicial: {theta0_deg:.1f}°")
print(f"Massa: {m:.2f} kg | Comprimento: {L:.2f} m")

# Gráfico
plt.figure(figsize=(10,5))
plt.plot(t, np.degrees(theta), label='Ângulo (°)')
plt.title('Simulação do Pêndulo Simples')
plt.xlabel('Tempo (s)')
plt.ylabel('Ângulo (graus)')
plt.grid(True)
plt.legend()
plt.show()
#JOOOOJ