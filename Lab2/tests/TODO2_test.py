import unittest
import numpy as np
import sys
import os

try:
    dossier_actuel = os.path.dirname(os.path.abspath(__file__))
except NameError:
    dossier_actuel = os.getcwd()

dossier_parent = os.path.abspath(os.path.join(dossier_actuel, '..'))
if dossier_parent not in sys.path:
    sys.path.append(dossier_parent)

from classical_solver.simulated_annealing import SimulatedAnnealing

class TestSimulatedAnnealing(unittest.TestCase):
    def test_simple_qubo_minimization(self):
        Q = np.array([[-5,  0], 
                      [ 0,  3]])
        
        sa = SimulatedAnnealing(Q, initial_temp=10.0, decreasing_factor=0.95, num_steps=50, stopping_temperature=0.01)
        best_conf, best_energy = sa.solve()
        
        np.testing.assert_array_equal(best_conf, [1, 0])
        self.assertEqual(best_energy, -5)

if __name__ == '__main__':
    unittest.main(exit=False)