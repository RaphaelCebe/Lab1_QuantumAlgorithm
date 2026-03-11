# Let's now create some fancy display methods in the MaxCutProblem class.
# TODO 5: Create a method display_graph() which displays the graph associated to your instances (nodes and edges)
# TODO 6: Create a method display_solution(solution) which displays the graph nodes with, two colors, one for each possible value of the
# variables of the domain.
# To do this, you can get some inspiration from the code in the documentatio:
# https://networkx.org/documentation/stable/auto_examples/drawing/plot_labels_and_colors.html
import networkx as nx
from sympy import sympify, symbols
import matplotlib.pyplot as plt

# TODO 1
class MaxCutProblem:
    def __init__(self, graph):
        self.graph = graph
        self.expr = None

    # TODO 2
    def to_sympy_expr(self):
        if self.expr is not None:
            return self.expr

        expr_str = ""
        for u, v in self.graph.edges():
            expr_str += f"- s_{u}*s_{v} "

        if expr_str == "":
            expr_str = "0"

        self.expr = sympify(expr_str)
        return self.expr

    # TODO 3
    def eval(self, solution):
        expression = self.to_sympy_expr()
        subs_dict = {symbols(k): v for k, v in solution.items()}
        return expression.subs(subs_dict)
    # TODO 5
    def display_graph(self):
        pos = nx.spring_layout(self.graph)
        nx.draw(self.graph, pos, with_labels=True, node_color='lightgrey', node_size=800, font_weight='bold')
        plt.show()

    # TODO 6
    def display_solution(self, solution):
        color_map = []
        for node in self.graph.nodes():
            node_key = f"s_{node}"
            if solution.get(node_key) == 1:
                color_map.append('skyblue')
            else:
                color_map.append('salmon')

        pos = nx.spring_layout(self.graph)
        nx.draw(self.graph, pos, with_labels=True, node_color=color_map, node_size=800, font_weight='bold')
        plt.show()