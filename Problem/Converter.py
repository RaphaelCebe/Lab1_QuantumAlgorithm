from sympy import symbols
from .IsingProblem import IsingProblem
# TODO 15
def qubo_to_ising(qubo_prob):
    expr = qubo_prob.to_sympy_expr()
    subs_dict = {}

    for sym in expr.free_symbols:
        idx = str(sym).split('_')[1]
        subs_dict[sym] = (symbols(f's_{idx}') + 1) / 2

    new_expr = expr.subs(subs_dict).expand()
    return IsingProblem(str(new_expr))

# TODO 16
def ising_to_qubo_expr(ising_prob):
    expr = ising_prob.to_sympy_expr()
    subs_dict = {}
    for sym in expr.free_symbols:
        idx = str(sym).split('_')[1]
        subs_dict[sym] = 2 * symbols(f'x_{idx}') - 1

    new_expr = expr.subs(subs_dict).expand()
    return new_expr