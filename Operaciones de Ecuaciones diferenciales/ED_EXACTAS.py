import sympy as sp

def resolver_ecuacion_diferencial_exacta(M_expr, N_expr, x, y):
    """
    Resuelve una ecuación diferencial exacta de la forma M(x, y)dx + N(x, y)dy = 0.

    Parámetros:
    - M_expr: expresión para M(x, y).
    - N_expr: expresión para N(x, y).
    - x: símbolo que representa la variable independiente x.
    - y: símbolo que representa la variable dependiente y.

    Retorna:
    - Solución general de la ecuación diferencial.
    """

    # Derivadas parciales
    dM_dy = sp.diff(M_expr, y)
    dN_dx = sp.diff(N_expr, x)

    # Verificación de exactitud
    if dM_dy != dN_dx:
        return "La ecuación no es exacta."

    # Encontrar la función potencial Psi(x, y)
    Psi = sp.integrate(M_expr, x) + sp.Function('h')(y)

    # Encontrar h(y)
    dPsi_dy = sp.diff(Psi, y)
    h_expr_solutions = sp.solve(dPsi_dy - N_expr, sp.Function('h')(y))

    if not h_expr_solutions:
        return "No se pudo encontrar una solución para h(y)."

    h_expr = h_expr_solutions[0]

    # Función potencial completa
    Psi = Psi.subs(sp.Function('h')(y), h_expr)

    # Solución general Psi(x, y) = C
    C = sp.symbols('C')
    solucion = sp.Eq(Psi, C)

    return solucion

# Ejemplo de uso
x, y = sp.symbols('x y')
M_expr = 2*x*y + y**2
N_expr = x**2 + 2*x*y

solucion = resolver_ecuacion_diferencial_exacta(M_expr, N_expr, x, y)
print(solucion)
