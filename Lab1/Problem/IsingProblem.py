import networkx as nx
from sympy import sympify, symbols


class IsingProblem:
    def __init__(self, input_data):
        self.expr = None

        if isinstance(input_data, str):
            self.expr = sympify(input_data)

        elif isinstance(input_data, nx.Graph):
            expr_terms = []

            for node, data in input_data.nodes(data=True):
                w_i = data.get("weight", 0.0)
                if w_i != 0:
                    expr_terms.append(f"({w_i})*s_{node}")

            for u, v, data in input_data.edges(data=True):
                w_ij = data.get("weight", 1.0)
                expr_terms.append(f"({w_ij})*s_{u}*s_{v}")

            expr_str = " + ".join(expr_terms) if expr_terms else "0"
            self.expr = sympify(expr_str)

        else:
            raise ValueError("Input must be either a string or a NetworkX graph.")

    def to_sympy_expr(self):
        return self.expr

    def get_cost(self, solution):
        subs_dict = {symbols(k): v for k, v in solution.items()}
        return float(self.expr.subs(subs_dict))

    def eval(self, solution):
        return self.get_cost(solution)
