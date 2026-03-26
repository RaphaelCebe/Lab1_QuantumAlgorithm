import numpy as np
import random
from sympy import sympify

class QuboProblem:
    def __init__(self, matrix):
        self.Q = np.array(matrix)
        self.expr = None

        if self.Q.ndim != 2 or self.Q.shape[0] != self.Q.shape[1]:
            raise ValueError("Q must be a square matrix.")

        is_symmetric = np.allclose(self.Q, self.Q.T)
        is_upper_triangular = np.allclose(self.Q, np.triu(self.Q))

        if not (is_symmetric or is_upper_triangular):
            raise ValueError("Q should be symmetric or upper triangular.")

    def to_sympy_expr(self):
        if self.expr is not None:
            return self.expr

        n = self.Q.shape[0]
        terms = []

        for i in range(n):
            for j in range(n):
                if self.Q[i, j] != 0:
                    terms.append(f"({self.Q[i, j]})*x_{i}*x_{j}")

        expr_str = " + ".join(terms) if terms else "0"
        self.expr = sympify(expr_str)
        return self.expr

    def eval(self, solution):
        n = self.Q.shape[0]
        x = np.zeros(n)

        for i in range(n):
            x[i] = solution.get(f'x_{i}', 0)

        return float(x.T @ self.Q @ x)

    def gen_neighbor_sol(self, current_sol):
        neighbor = current_sol.copy()
        key_to_flip = random.choice(list(neighbor.keys()))
        neighbor[key_to_flip] = 1 - neighbor[key_to_flip]
        return neighbor
