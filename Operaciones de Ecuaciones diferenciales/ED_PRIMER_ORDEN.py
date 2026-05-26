import sympy as sp

def resolver_ecuacion_diferencial_1er_orden(ecuacion, y, x):
    """
    Resuelve una ecuación diferencial de primer orden.

    Parámetros:
    ecuacion (sympy.Expr): La ecuación diferencial de primer orden.
    y (sympy.Function): La función dependiente.
    x (sympy.Symbol): La variable independiente.

    Retorna:
    sympy.Expr: La solución general de la ecuación diferencial.
    """
    # Resolver la ecuación diferencial usando dsolve
    solucion = sp.dsolve(ecuacion, y(x))
    return solucion

# Definir las variables y la función
x = sp.Symbol('x')
y = sp.Function('y')

# Definir la ecuación diferencial, por ejemplo: dy/dx + y = e^x
ecuacion = sp.Eq(y(x).diff(x) + y(x), sp.exp(x))

# Resolver la ecuación
solucion = resolver_ecuacion_diferencial_1er_orden(ecuacion, y, x)

# Mostrar la solución
print(solucion)
