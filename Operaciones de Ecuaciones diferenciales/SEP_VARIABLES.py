import sympy as sp

def separar_variables(edo):
    """
    Resuelve una ecuación diferencial ordinaria mediante el método de separación de variables.

    Parámetros:
    edo (sympy.Eq): Ecuación diferencial de la forma dy/dx = g(x)h(y)

    Retorna:
    solucion (sympy.Eq): Solución de la ecuación diferencial
    """
    # Definir las variables y la función
    x, y = sp.symbols('x y')
    f = sp.Function('f')(x)

    # Extraer la ecuación diferencial
    lhs, rhs = edo.lhs, edo.rhs

    # Separar las variables
    separada = sp.Eq(lhs / rhs.subs(y, f), 1)

    # Integrar ambos lados
    lhs_integral = sp.integrate(1 / rhs.subs(y, y), y)
    rhs_integral = sp.integrate(separada.rhs, x)

    # Encontrar la constante de integración
    C = sp.symbols('C')
    solucion = sp.Eq(lhs_integral, rhs_integral + C)

    return solucion

# Definir las variables
x, y = sp.symbols('x y')
f = sp.Function('f')(x)

# Ejemplo de ecuación diferencial: dy/dx = xy
edo = sp.Eq(f.diff(x), x*y)

# Resolver la ecuación diferencial
solucion = separar_variables(edo)
print(f"La solución de la ecuación diferencial es: {solucion}")