import numpy as np
import matplotlib.pyplot as plt
import math

# ---------------------------------------------------
# 1. FUNCION
# ---------------------------------------------------
def f(x):
    return math.cos(x)**2 - 0.5*x*math.exp(0.3*x) + 5

def df(x):
    return -math.sin(2*x) - 0.5*math.exp(0.3*x) - 0.15*x*math.exp(0.3*x)

# ---------------------------------------------------
# 2. BISECCION
# ---------------------------------------------------
def biseccion(a, b, tol=1e-6, max_iter=100):
    tabla = []
    fa, fb = f(a), f(b)
    if fa*fb > 0:
        return None, tabla
    for i in range(1, max_iter+1):
        c = (a+b)/2
        fc = f(c)
        error = abs(b-a)
        tabla.append([i,a,b,c,fa,fb,fc,error])
        if abs(fc) < tol:
            break
        if fa*fc < 0:
            b = c
            fb = fc
        else:
            a = c
            fa = fc
    return c, tabla

# ---------------------------------------------------
# 3. NEWTON-RAPHSON
# ---------------------------------------------------
def newton(x0, tol=1e-6, max_iter=100):
    tabla = []
    x = x0
    for i in range(1,max_iter+1):
        fx = f(x)
        dfx = df(x)
        if dfx == 0:
            break
        x1 = x - fx/dfx
        error = abs(x1-x)
        tabla.append([i,x,fx,dfx,x1,error])
        if error < tol:
            break
        x = x1
    return x, tabla

# ---------------------------------------------------
# 4. SECANTE
# ---------------------------------------------------
def secante(x0,x1,tol=1e-6,max_iter=100):
    tabla=[]
    for i in range(1,max_iter+1):
        f0,f1 = f(x0), f(x1)
        if f1-f0==0:
            break
        x2 = x1 - f1*(x1-x0)/(f1-f0)
        error = abs(x2-x1)
        tabla.append([i,x0,x1,x2,f0,f1,error])
        if error < tol:
            break
        x0,x1 = x1,x2
    return x2, tabla

# ---------------------------------------------------
# 5. BUSQUEDA DE INTERVALOS POSITIVOS
# ---------------------------------------------------
def buscar_intervalos(xmax=10, paso=0.5):
    intervalos=[]
    x=0
    while x<xmax:
        if f(x)*f(x+paso)<0:
            intervalos.append((x,x+paso))
        x+=paso
    return intervalos

# ---------------------------------------------------
# 6. GRAFICO DE LA FUNCION
# ---------------------------------------------------
def graficar_funcion():
    X = np.linspace(0,10,400)
    Y = [f(x) for x in X]
    plt.figure(figsize=(8,5))
    plt.plot(X,Y,label='f(x)')
    plt.axhline(0,color='black',linewidth=0.8)
    plt.grid()
    plt.title("f(x) = cos²(x) - 0.5 x e^(0.3x) + 5")
    plt.legend()
    plt.show()

# ---------------------------------------------------
# 7. PROGRAMA PRINCIPAL
# ---------------------------------------------------
if __name__=="__main__":
    print("Buscando intervalos positivos...")
    intervalos = buscar_intervalos()
    print("Intervalos encontrados:", intervalos)

    for idx,(a,b) in enumerate(intervalos):
        print(f"\n==== Raíz {idx+1} en [{a},{b}] ====")
        rb, tb = biseccion(a,b)
        print("Bisección:", rb)
        rn, tn = newton((a+b)/2)
        print("Newton:", rn)
        rs, ts = secante(a,b)
        print("Secante:", rs)

    graficar_funcion()
    print("\nCálculo completado.")
