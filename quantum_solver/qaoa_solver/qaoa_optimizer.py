import numpy as np
from scipy.optimize import minimize
from quantum_solver.qaoa_solver.qaoa_mixers import add_ising_mixer_ham, add_ising_problem_ham, QuantumCircuit
class QAOALocalOptimizer:
    def __init__(self, simulator, gamma_bounds, beta_bounds, p, shots, opt_method):
        """
        Constructeur de l'optimiseur QAOA.
        """
        self.simulator = simulator
        self.gamma_bounds = gamma_bounds
        self.beta_bounds = beta_bounds
        self.p = p
        self.shots = shots
        self.opt_method = opt_method

    def _run_circuit(self, angles, qc):
        """
        Assigne les angles au circuit et l'exécute sur le simulateur.
        Retourne le dictionnaire des résultats (counts).
        """
     
        bound_qc = qc.assign_parameters(angles)
        
        result = self.simulator.run(bound_qc, shots=self.shots, seed_simulator=42).result()
        return result.get_counts()

    def get_expectation_value(self, angles, qc, problem):
        """
        Exécute le circuit et calcule le coût moyen (l'énergie) du problème Ising.
        """
        counts = self._run_circuit(angles, qc)
        avg_cost = 0.0
        
        for bitstring, count in counts.items():
       
            spins = [1 if bit == '0' else -1 for bit in reversed(bitstring)]
            
            cost = 0.0
            for pauli_str, weight in problem.to_list():
                weight = float(weight.real)
                term_value = 1.0
                
                for i, char in enumerate(reversed(pauli_str)):
                    if char == 'Z':
                        term_value *= spins[i] 
                        
                cost += weight * term_value
            avg_cost += cost * (count / self.shots)
            
        return avg_cost
    
    def _build_qaoa_circuit(self, problem, p):
        """
        Construit un circuit QAOA à p couches pour un problème donné.
        """
        n = problem.num_qubits
        qc = QuantumCircuit(n)
        qc.h(range(n))
        
        for layer in range(p):
            qc, _ = add_ising_problem_ham(qc, problem, n)
            qc, _ = add_ising_mixer_ham(qc, problem, n)
            
        qc.measure_all()
        return qc

    def run_without_optimization(self, problem, p, angles):
        """
        Crée et exécute le circuit QAOA une seule fois avec des angles fixes.
        Retourne : Expectation value, meilleure solution (bitstring), et les angles.
        """
        qc = self._build_qaoa_circuit(problem, p)
        
        exp_val = self.get_expectation_value(angles, qc, problem)
        
        counts = self._run_circuit(angles, qc)
        best_solution = max(counts, key=counts.get) 
        
        return exp_val, best_solution, angles

    def optimize(self, problem, p):
        """
        Trouve les angles optimaux pour minimiser l'Expectation Value.
        Retourne : La meilleure Expectation Value, la meilleure solution, et les angles optimisés.
        """
        qc = self._build_qaoa_circuit(problem, p)
        
        def objective(angles):
            return self.get_expectation_value(angles, qc, problem)
    
        initial_gammas = [np.random.uniform(self.gamma_bounds[0], self.gamma_bounds[1]) for _ in range(p)]
        initial_betas = [np.random.uniform(self.beta_bounds[0], self.beta_bounds[1]) for _ in range(p)]
        initial_angles = initial_gammas + initial_betas
        
        bounds = [self.gamma_bounds] * p + [self.beta_bounds] * p
        
        print(f"Début de l'optimisation pour p={p}")
        result = minimize(
            objective,             
            initial_angles,        
            method=self.opt_method,
            bounds=bounds         
        )
        
        optimized_angles = result.x
        final_exp_val = result.fun
        
        counts = self._run_circuit(optimized_angles, qc)
        best_solution = max(counts, key=counts.get)
        
        return final_exp_val, best_solution, optimized_angles, result.nfev