import networkx as nx
import numpy as np

from Problem.MaxCutProblem import MaxCutProblem
from Problem.QuboProblem import QuboProblem
from Algorithm.Classical_Algorithm.Exhaustive_search import exhaustive_search
from Algorithm.Classical_Algorithm.Local_search import local_search_qubo

def test_maxcut():
    print("--- Test Max-Cut ---")
    G = nx.Graph()
    G.add_edges_from([(1, 2), (2, 3), (1, 3)])
    problem = MaxCutProblem(G)
    
    best_sol, best_cost = exhaustive_search(problem, opt_type='max')
    print(f"Meilleure solution : {best_sol}")
    print(f"Coût max trouvé : {best_cost}")

def test_qubo_local():
    print("\n--- Test QUBO Local Search ---")
    Q = np.array([[1, -2], 
                  [0, 1]])
    problem = QuboProblem(Q)
    
    init_sol = {'x_0': 0, 'x_1': 0}
    best_sol, best_cost = local_search_qubo(problem, init_sol, opt_type='min')
    print(f"Meilleure solution locale : {best_sol}")
    print(f"Coût min trouvé : {best_cost}")

if __name__ == "__main__":
    test_maxcut()
    test_qubo_local()
