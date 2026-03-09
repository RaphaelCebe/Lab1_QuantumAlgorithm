# TODO 18: Create a new class TspProblem which can be used to create an instance of the TSP problem.
#         Add a method eval which returns the solution to a given instance
#         Add a method display_solution(solution) which displays the solution to the TSP problem
# Create a toy instance and check that your code is working as expected.

import networkx as nx
import matplotlib.pyplot as plt
import itertools
import random

# TODO 18
class TspProblem:
    def __init__(self, graph):
        self.graph = graph
        self.cities = list(graph.nodes)

    def eval(self, solution):
        cost = 0
        n = len(solution)
        for i in range(n):
            u = solution[i]
            v = solution[(i + 1) % n]
            cost += self.graph[u][v]['weight']
        return cost

    def display_solution(self, solution):
        pos = nx.spring_layout(self.graph)
        nx.draw(self.graph, pos, node_color='lightgrey', with_labels=True, font_weight='bold')
        n = len(solution)
        edges = [(solution[i], solution[(i + 1) % n]) for i in range(n)]
        nx.draw_networkx_edges(self.graph, pos, edgelist=edges, edge_color='red', width=2.5)

        plt.show()
