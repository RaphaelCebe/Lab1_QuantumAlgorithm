import numpy as np

#on adapte le code du simulated annealing
class SimulatedAnnealingTSP:
    def __init__(self, distance_matrix, initial_temp=100.0, decreasing_factor=0.99, num_steps=100, stopping_temperature=0.01):
        self.distance_matrix = np.array(distance_matrix)
        self.n = self.distance_matrix.shape[0]
        self.initial_temp = initial_temp
        self.decreasing_factor = decreasing_factor
        self.num_steps = num_steps
        self.stopping_temperature = stopping_temperature
        
    def energy(self, route):
        total_distance = 0
        for i in range(self.n):
            city_a = route[i]
            city_b = route[(i + 1) % self.n] 
            total_distance += self.distance_matrix[city_a, city_b]
        return total_distance
        
    def solve(self):
        #état initial est une permutation aléatoire
        current_conf = np.random.permutation(self.n)
        temperature = self.initial_temp
        current_energy = self.energy(current_conf)
        
        while temperature > self.stopping_temperature:
            for _ in range(self.num_steps):
                
                # 3. Swap entre 2 villes pour le nouveau voisin
                idx1, idx2 = np.random.choice(self.n, 2, replace=False)
                new_conf = current_conf.copy()
                new_conf[idx1], new_conf[idx2] = new_conf[idx2], new_conf[idx1]
                
                new_energy = self.energy(new_conf)
                delta = new_energy - current_energy
                
                if delta < 0 or np.random.rand() < np.exp(-delta / temperature):
                    current_conf = new_conf
                    current_energy = new_energy
                    
            temperature = temperature * self.decreasing_factor
            
        return current_conf, current_energy