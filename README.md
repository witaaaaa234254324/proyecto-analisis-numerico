# Desafío de Métodos Numéricos para la Determinación de Raíces

Este proyecto tiene como objetivo implementar y comparar métodos numéricos para encontrar las raíces de diversas ecuaciones, incluyendo un análisis gráfico y una solución aproximada con Python y Excel.

---

## 📂 Estructura del Repositorio

metodos-numericos/
│
├─ index.html # Página principal con menú a los ejercicios
├─ ejer1.html # Ejercicio 1: x³ - e^(0.8x) = 20
├─ ejer2.html # Ejercicio 2: 3·sin(0.5x) - 0.5x + 2 = 0
├─ ejer3.html # Ejercicio 3: x³ - x²·e^(-0.5x) - 3x = -1
├─ ejer4.html # Ejercicio 4: cos²x - 0.5x·e^(0.3x) + 5 = 0
│
├─ excel/ # Archivos Excel con los métodos implementados paso a paso
│ ├─ ejer1.xlsx
│ ├─ ejer2.xlsx
│ ├─ ejer3.xlsx
│ └─ ejer4.xlsx
│
├─ codigo/ # Archivos Python con implementación de métodos numéricos
  ├─ ejer1.py
  ├─ ejer2.py
  ├─ ejer3.py
  └─ ejer4.py

---

## 💻 Contenido de los Archivos

### HTML
- `index.html` → Menú interactivo que enlaza a los ejercicios.
- `ejer1.html` a `ejer4.html` → Cada página permite ingresar parámetros y ejecutar los métodos: **Bisección, Newton-Raphson, Secante**, mostrando los resultados paso a paso y gráficos.

### Excel
- Cada archivo `.xlsx` contiene:
  - Implementación de los tres métodos paso a paso.
  - Iteraciones, valores de las funciones, derivadas y errores.
  - Gráficos de la función y aproximación de raíces.

### Python
- Cada archivo `.py` implementa los tres métodos numéricos:
  - **Bisección**
  - **Newton-Raphson**
  - **Secante**
- Genera tablas de iteración y gráficos comparativos de error y función.
- Los scripts están diseñados para ejecutarse en Python 3.

---

## ⚙️ Dependencias Python

Para correr los scripts Python, instala estas librerías (si no las tienes):

```bash
pip install numpy matplotlib

numpy → para operaciones matemáticas y manejo de arrays.

matplotlib → para graficar la función y los errores de los métodos.

Nota: Los scripts no requieren otras librerías externas y están listos para ejecutarse en cualquier entorno Python 3.

🚀 Cómo ejecutar

Abre terminal o tu IDE de Python en la carpeta codigo.

Ejecuta el script del ejercicio deseado, por ejemplo:
python ejer2.py

El script:

Imprimirá las iteraciones de cada método en consola.

Generará gráficos de la función y la comparación de errores entre los métodos.

📈 Visualización Web

Puedes abrir index.html en cualquier navegador moderno.

La página permite:

Ejecutar los métodos numéricos en tiempo real.

Ver tablas paso a paso de iteraciones y errores.

Graficar la función y la evolución de las aproximaciones a la raíz.
✅ Notas

Todos los archivos están organizados para que el repositorio sea autoexplicativo.

GitHub Pages ya permite abrir la página web funcional en:
https://witaaaaa234254324.github.io/proyecto-analisis-numerico/?authuser=2