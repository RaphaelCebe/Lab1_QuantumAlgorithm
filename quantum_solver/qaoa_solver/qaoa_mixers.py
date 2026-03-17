from qiskit import QuantumCircuit
from qiskit.circuit import Parameter

def add_ising_mixer_ham(qc, ising_problem, n):
    beta = Parameter(f'beta_{qc.num_parameters}')
    # Application de la rotation Rx sur tous les qubits-->revient à faire l'hamiltonien de mélange
    for i in range(n):
        qc.rx(2 * beta, i)
    return qc, [beta]

def add_ising_problem_ham(qc, ising_problem, n):
    gamma = Parameter(f'gamma_{qc.num_parameters}')
    for pauli_str, coeff in ising_problem.to_list():
        weight = float(coeff.real)
        z_indices = [i for i, char in enumerate(reversed(pauli_str)) if char == 'Z']
        # S'il y a un seul Z, c'est un terme linéaire-->porte RZ
        if len(z_indices) == 1:
            qc.rz(2 * weight * gamma, z_indices[0])
        # S'il y a deux Z, c'est un terme quadratique-->porte RZZ pour l'interaction entre 2 qubits
        elif len(z_indices) == 2:
            qc.rzz(2 * weight * gamma, z_indices[0], z_indices[1])
    return qc, [gamma]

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

    def test_add_ising_problem_ham(self):
        from qiskit.quantum_info import SparsePauliOp
        n = 3
        qc = QuantumCircuit(n)
        dummy_problem = SparsePauliOp.from_list([("ZZI", 1.0), ("IZZ", -0.5)])
        qc, params = add_ising_problem_ham(qc, dummy_problem, n)
        # Vérifications
        self.assertEqual(len(params), 1)
        self.assertTrue(params[0].name.startswith('gamma'))
        self.assertEqual(qc.num_parameters, 1)
        self.assertEqual(len(qc.data), 2)
        self.assertEqual(qc.data[0].operation.name, 'rzz')
if __name__ == '__main__':
    unittest.main()
    