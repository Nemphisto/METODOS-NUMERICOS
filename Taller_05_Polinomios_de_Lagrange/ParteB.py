import os
import numpy as np
import matplotlib.pyplot as plt


carpeta = os.path.dirname(os.path.abspath(__file__))


def lagrange(xs, ys, x):
    """Evalúa en x el polinomio de Lagrange que pasa por los puntos (xs[k], ys[k])."""
    n = len(xs)
    P = 0
    for k in range(n):
        L = 1
        for i in range(n):
            if i != k:
                L = L * (x - xs[i]) / (xs[k] - xs[i])
        P = P + ys[k] * L
    return P


# --- ejercicios Parte B ---
print("P(2.5) =", f"{lagrange([1, 2, 3], [1, 2, 2], 2.5):.6f}")
print("P(2)   =", f"{lagrange([1, 4, 9], [1, 2, 3], 2):.6f}")

for nodos in ([1, 4, 9, 16], [0, 1, 4, 9], [1, 2.25, 4]):
    xs_n = np.array(nodos, dtype=float)
    err = abs(np.sqrt(2) - lagrange(xs_n, np.sqrt(xs_n), 2))
    print(f"Error nodos {nodos}: {err:.6f}")

# --- Gráfica 1. Polinomios base y aproximación de sqrt(x) ---
xs_a = np.array([1.0, 4.0, 9.0])
ys_a = np.sqrt(xs_a)
x_g1 = np.linspace(0, 10, 400)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.8))

for k, vec in enumerate(([1, 0, 0], [0, 1, 0], [0, 0, 1])):
    ax1.plot(x_g1, lagrange(xs_a, vec, x_g1), label=f"$L_{k}(x)$")
    ax1.scatter(xs_a, vec, zorder=5)
ax1.axhline(0, color="gray", lw=0.8, ls="--")
ax1.set_title("Gráfica 1 (a): Polinomios base de Lagrange")
ax1.set_xlabel("x")
ax1.set_ylabel("$L_k(x)$")
ax1.legend()
ax1.grid(True, alpha=0.3)

ax2.plot(x_g1, np.sqrt(x_g1), "k-", lw=2, label=r"$f(x) = \sqrt{x}$")
ax2.plot(x_g1, lagrange(xs_a, ys_a, x_g1), "--", label="Lagrange grado 2")
ax2.plot(x_g1, lagrange([1.0, 4.0], [1.0, 2.0], x_g1), ":", label="Recta por (1,1) y (4,2)")
ax2.scatter(xs_a, ys_a, color="red", zorder=5, label="Datos")
ax2.set_title(r"Gráfica 1 (b): Interpolación de $\sqrt{x}$")
ax2.set_xlabel("x")
ax2.set_ylabel("y")
ax2.legend()
ax2.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig(os.path.join(carpeta, "grafica_1_lagrange.png"), dpi=150)
plt.show()

# --- Gráfica 2. Fenómeno de Runge ---
f = lambda x: 1.0 / (1.0 + x**2)
x_eval = np.linspace(-5, 5, 1001)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.8))

ax1.plot(x_eval, f(x_eval), "k-", lw=2, label=r"$f(x) = \frac{1}{1+x^2}$")
for n in (4, 8, 12):
    xs_eq = np.linspace(-5, 5, n + 1)
    P_eq = lagrange(xs_eq, f(xs_eq), x_eval)
    err_eq = np.max(np.abs(f(x_eval) - P_eq))
    print(f"Error máx equiespaciados n={n}: {err_eq:.4f}")
    ax1.plot(x_eval, P_eq, label=f"Equiespaciados n={n}")
    if n == 12:
        ax1.scatter(xs_eq, f(xs_eq), color="red", s=25, zorder=5, label="Nodos n=12")

ax1.set_ylim(-4, 2)
ax1.set_title("Gráfica 2 (a): Fenómeno de Runge (equiespaciados)")
ax1.set_xlabel("x")
ax1.set_ylabel("y")
ax1.legend()
ax1.grid(True, alpha=0.3)

n = 12
k = np.arange(n + 1)
xs_cheb = 5 * np.cos((2 * k + 1) * np.pi / (2 * (n + 1)))
P_cheb = lagrange(xs_cheb, f(xs_cheb), x_eval)
err_cheb = np.max(np.abs(f(x_eval) - P_cheb))
print(f"Error máx Chebyshev n=12: {err_cheb:.4f}")

ax2.plot(x_eval, f(x_eval), "k-", lw=2, label=r"$f(x) = \frac{1}{1+x^2}$")
ax2.plot(x_eval, P_cheb, "g--", label="Chebyshev n=12")
ax2.scatter(xs_cheb, f(xs_cheb), color="darkgreen", s=25, zorder=5, label="Nodos Chebyshev")
ax2.set_ylim(-0.5, 1.5)
ax2.set_title("Gráfica 2 (b): Nodos de Chebyshev (n=12)")
ax2.set_xlabel("x")
ax2.set_ylabel("y")
ax2.legend()
ax2.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig(os.path.join(carpeta, "grafica_2_runge.png"), dpi=150)
plt.show()
