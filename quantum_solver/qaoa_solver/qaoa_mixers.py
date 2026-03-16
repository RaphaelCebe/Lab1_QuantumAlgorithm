from qiskit import QuantumCircuit
from qiskit.circuit import Parameter

def add_ising_mixer_ham(qc, ising_problem, n):
    beta = Parameter(f'beta_{qc.num_parameters}')
    # Application de la rotation Rx sur tous les qubits-->revient à faire l'hamiltonien de mélange
    for i in range(n):
        qc.rx(2 * beta, i)
    return qc, [beta]


# TEST UNITAIRE
import unittest

class TestQAOAMixers(unittest.TestCase):
    def test_add_ising_mixer_ham(self):
        n = 3
        qc = QuantumCircuit(n)
        qc, params = add_ising_mixer_ham(qc, None, n)
        self.assertEqual(len(params), 1)
        self.assertEqual(params[0].name, 'beta_0')
        self.assertEqual(qc.num_parameters, 1)
        self.assertEqual(len(qc.data), 3)
        self.assertEqual(qc.data[0].operation.name, 'rx')
if __name__ == '__main__':
    unittest.main()
