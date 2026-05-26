import sympy as sp

def solve_homogeneous_ode(f_expr):
    x, y = sp.symbols('x y')
    v = sp.Function('v')(x)

    # Realizamos la sustitución y = vx, entonces dy/dx = v + x dv/dx
    y_expr = v * x
    dy_dx = sp.diff(y_expr, x)

    # Definimos la ecuación diferencial en términos de v y x
    ode = sp.Eq(dy_dx, f_expr.subs(y/x, v))

    # Resolvemos la ecuación diferencial para v(x)
    v_solution = sp.dsolve(ode, v)

    # Sustituimos v = y/x para obtener la solución en términos de y y x
    general_solution = v_solution.rhs.subs(v, y/x)

    return general_solution

# Definimos la función f(y/x)
v = sp.symbols('v')
f_v = v**2 + 1  # Por ejemplo, f(y/x) = (y/x)^2 + 1

# Llamamos a la función para resolver la EDO homogénea
solution = solve_homogeneous_ode(f_v)
print(f"La solución general de la ecuación diferencial homogénea es: {solution}")
