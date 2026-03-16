import numpy as np

class SimulatedAnnealing:
    def __init__(self, qubo_matrix, initial_temp=100.0, decreasing_factor=0.99, num_steps=100, stopping_temperature=0.01):
        self.Q = np.array(qubo_matrix)
        self.n = self.Q.shape[0]
        self.initial_temp = initial_temp
        self.decreasing_factor = decreasing_factor
        self.num_steps = num_steps
        self.stopping_temperature = stopping_temperature
        self.Q_sym = self.Q + self.Q.T
        
    # permet de calculer l'energie d'une configuration
    def energy(self, x):
        # x^T*Q*x
        return np.dot(x.T, np.dot(self.Q, x))
        
    def solve(self):
        # initialisation
        current_conf = np.random.randint(2, size=self.n)
        temperature = self.initial_temp
        current_energy = self.energy(current_conf)
        
        # boucle
        while temperature > self.stopping_temperature:
            for i in range(self.num_steps):
                # création du voisin
                index = np.random.randint(self.n)
                """TODO2
                new_conf = current_conf.copy()
                new_conf[index] = 1 - new_conf[index]
                
                # établissement des énergies des 2 configurations et calcul du delta
                new_energy = self.energy(new_conf)
                delta = new_energy - current_energy
                """
                delta_x = 1-2 * current_conf[index]
                influence = np.dot(self.Q_sym[index, :], current_conf) - self.Q_sym[index, index] * current_conf[index]
                delta = delta_x * (self.Q[index, index] + influence)
        
                if delta < 0 or np.random.rand() < np.exp(-delta/temperature):
                    '''TODO2
                    current_conf = new_conf
                    current_energy = new_energy
                    '''
                    current_conf[index]=1-current_conf[index]
                    current_energy += delta
            temperature = temperature * self.decreasing_factor
            
        return current_conf, current_energy