import numpy as np
import matplotlib.pyplot as plt
import math

# ---------------------------------------------------
# 1. DEFINICIÓN DE LA FUNCIÓN
# ---------------------------------------------------
def f(x):
    return x**3 - x**2*math.exp(-0.5*x) - 3*x + 1

def df(x):
    return 3*x**2 - 2*x*math.exp(-0.5*x) + 0.5*x**2*math.exp(-0.5*x) - 3  # Derivada para Newton


# ---------------------------------------------------
# 2. MÉTODO DE BISECCIÓN
# ---------------------------------------------------
def biseccion(a, b, tol=1e-6, max_iter=100):
    tabla = []
    for i in range(1, max_iter+1):
        c = (a + b) / 2
        fa, fb, fc = f(a), f(b), f(c)

        error = abs(b - a)

        tabla.append([i, a, b, c, fa, fb, fc, error])

        if fc == 0 or error < tol:
            break

        if fa * fc < 0:
            b = c
        else:
            a = c

    return c, tabla


# ---------------------------------------------------
# 3. MÉTODO DE NEWTON-RAPHSON
# ---------------------------------------------------
def newton(x0, tol=1e-6, max_iter=100):
    tabla = []
    for i in range(1, max_iter+1):
        fx = f(x0)
        dfx = df(x0)

        if dfx == 0:
            break

        x1 = x0 - fx/dfx
        error = abs(x1 - x0)

        tabla.append([i, x0, fx, dfx, x1, error])

        if error < tol:
            break

        x0 = x1

    return x1, tabla


# ---------------------------------------------------
# 4. MÉTODO DE LA SECANTE
# ---------------------------------------------------
def secante(x0, x1, tol=1e-6, max_iter=100):
    tabla = []
    for i in range(1, max_iter+1):
        fx0, fx1 = f(x0), f(x1)

        if fx1 - fx0 == 0:
            break

        x2 = x1 - fx1*(x1 - x0)/(fx1 - fx0)
        error = abs(x2 - x1)

        tabla.append([i, x0, x1, x2, fx0, fx1, error])

        if error < tol:
            break

        x0, x1 = x1, x2

    return x2, tabla


# ---------------------------------------------------
# 5. BÚSQUEDA DE INTERVALOS CON CAMBIO DE SIGNO
# ---------------------------------------------------
def buscar_intervalos():
    intervalos = []
    x = -5
    while x < 5:  # revisamos un rango amplio
        if f(x)*f(x+0.5) < 0:
            intervalos.append((x, x+0.5))
        x += 0.5
    return intervalos


# ---------------------------------------------------
# 6. GRAFICO DE LA FUNCIÓN
# ---------------------------------------------------
def graficar_funcion():
    X = np.linspace(-5, 5, 400)
    Y = [f(x) for x in X]

    plt.figure(figsize=(8,5))
    plt.plot(X, Y, label="f(x)")
    plt.axhline(0, color="black", linewidth=0.8)
    plt.title("Función f(x) = x^3 - x^2 e^(-0.5x) - 3x + 1")
    plt.grid()
    plt.legend()
    plt.show()


# ---------------------------------------------------
# 7. GRAFICA DE EFECTIVIDAD (ERROR VS ITERACIÓN)
# ---------------------------------------------------
def graficar_efectividad(tab_b, tab_newt, tab_sec, titulo):
    plt.figure(figsize=(8,5))

    plt.semilogy([t[-1] for t in tab_b], label="Bisección")
    plt.semilogy([t[-1] for t in tab_newt], label="Newton")
    plt.semilogy([t[-1] for t in tab_sec], label="Secante")

    plt.xlabel("Iteración")
    plt.ylabel("Error (escala logarítmica)")
    plt.title("Comparativa de efectividad - " + titulo)
    plt.grid()
    plt.legend()
    plt.show()


# ---------------------------------------------------
# 8. PROGRAMA PRINCIPAL
# ---------------------------------------------------
if __name__ == "__main__":

    print("Buscando intervalos con cambio de signo...")
    ints = buscar_intervalos()
    print("Intervalos encontrados:", ints)

    soluciones = []

    for idx, (a,b) in enumerate(ints):
        print(f"\n===== RAÍZ {idx+1} en [{a}, {b}] =====")

        # Bisección
        rb, tb = biseccion(a, b)
        print("Bisección:", rb)

        # Newton — iniciamos en el punto medio
        x0 = (a+b)/2
        rn, tn = newton(x0)
        print("Newton:", rn)

        # Secante — usamos los extremos
        rs, ts = secante(a, b)
        print("Secante:", rs)

        # Guardar para gráfica comparativa
        soluciones.append((tb, tn, ts, f"Raíz {idx+1}"))

        # Graficar efectividad
        graficar_efectividad(tb, tn, ts, f"Raíz {idx+1}")

    # Graficar función
    graficar_funcion()

    print("\nCálculo completado.")
