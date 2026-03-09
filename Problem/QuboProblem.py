# TODO 9: In the QuboProblem class, create a method to_sympy_expr() that convert the QUBO matrix to a sympy expression.
# TODO 10: In the QuboProblem, create a method eval(solution) that evaluates the cost of a solution (it could simply trigger a vector-matrix
# multiplication, hence, not using the sympy expression).
# TODO 11: Create a toy matrix and check that your code is working as expected.


import numpy as np
from sympy import sympify, symbols
# TODO 8
class QuboProblem:
    def __init__(self, matrix):
        self.Q = np.array(matrix)
        self.expr = None

        if self.Q.ndim != 2 or self.Q.shape[0] != self.Q.shape[1]:
            raise ValueError("La matrice doit être carrée.")

        is_symmetric = np.allclose(self.Q, self.Q.T)
        is_upper_triangular = np.allclose(self.Q, np.triu(self.Q))

        if not (is_symmetric or is_upper_triangular):
            raise ValueError("La matrice doit être symétrique ou triangulaire supérieure.")
# TODO 9
    def to_sympy_expr(self):
        if self.expr is not None:
            return self.expr

        n = self.Q.shape[0]
        terms = []

        for i in range(n):
            for j in range(n):
                if self.Q[i, j] != 0:
                    terms.append(f"({self.Q[i, j]}) * x_{i} * x_{j}")

        expr_str = " + ".join(terms) if terms else "0"
        self.expr = sympify(expr_str)
        return self.expr

    # TODO 10
    def eval(self, solution):
        n = self.Q.shape[0]
        x = np.zeros(n)

        for i in range(n):
            x[i] = solution.get(f'x_{i}', 0)
        cost = x.T @ self.Q @ x
        return cost

    # TODO 11
print("--- Test de la classe QuboProblem ---")

Q_toy = [
    [1, -2,  3],
    [0, -1,  1],
    [0,  0,  2]
]