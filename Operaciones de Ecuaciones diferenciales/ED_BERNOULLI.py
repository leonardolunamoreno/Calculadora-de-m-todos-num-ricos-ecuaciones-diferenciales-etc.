import sympy as sp

def solve_bernoulli(p_func, q_func, n, x0, y0):
    # Definir las variables simbólicas
    x = sp.symbols('x')
    y = sp.Function('y')(x)

    # Definir la ecuación de Bernoulli
    eq = sp.Eq(y.diff(x) + p_func*y, q_func*y**n)

    # Resolver la ecuación de Bernoulli
    general_solution = sp.dsolve(eq, y)

    # Para encontrar la solución particular, usamos la condición inicial
    if y0 is not None:
        # Sustituimos la condición inicial para encontrar la constante
        C = sp.symbols('C1')
        particular_solution = general_solution.subs({x: x0, y: y0})
        particular_solution = sp.solve(particular_solution, C)

        # Sustituimos la constante en la solución general
        particular_solution = general_solution.subs(C, particular_solution[0])
        return particular_solution
    else:
        return general_solution

# Definir la ecuación de Bernoulli
# dy/dx + P(x)y = Q(x)y^n
P = 1/x  # Ejemplo: P(x) = 1/x
Q = x    # Ejemplo: Q(x) = x
n = 2    # Ejemplo: n = 2

# Condiciones iniciales (pueden ser None si no se usan)
x0 = 1
y0 = 1

# Resolver la ecuación
solution = solve_bernoulli(P, Q, n, x0, y0)
print(solution)