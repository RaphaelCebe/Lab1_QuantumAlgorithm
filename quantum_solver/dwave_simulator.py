import numpy as np

class DwaveSimulator:
    def __init__(self):
        """
        Initialise le simulateur D-Wave.
        """
        A_s = np.linspace(1.0, 0.0, 101).tolist()
        B_s = np.linspace(0.0, 1.0, 101).tolist()
        
        self.annealing_schedule = {
            'A': A_s,
            'B': B_s
        }
    def build_Hfinal(self, ising_problem, n):
        """
        Construit la matrice Hfinal à partir du problème Ising.
        
        ising_problem: Un tuple (h, J) où `h` est un dictionnaire des poids linéaires {i: w_i} et 
                        `J` un dictionnaire des poids quadratiques {(i, j): w_i,j}.
                              
        n: Le nombre total de qubits dans le système.
        return: La matrice Hfinal de taille (2^n, 2^n).
        """
        sigma_z = np.array([[1, 0], 
                            [0, -1]])
        identity = np.eye(2)
        
        # produit tensoriel pour un qubit i spécifique
        def get_sigma_z_i(target_i):
            op = np.array([1]) 
            for k in range(n):
                if k == target_i:
                    op = np.kron(op, sigma_z)
                else:
                    op = np.kron(op, identity)
            return op

        H_final = np.zeros((2**n, 2**n))
        h, J = ising_problem
        for i, weight in h.items():
            H_final += weight * get_sigma_z_i(i)
        for (i, j), weight in J.items():
            H_final += weight * (get_sigma_z_i(i) @ get_sigma_z_i(j))
            
        return H_final
    def build_Hinit(self, n):
        """
        Construction de la matrice hinit        
        """
        sigma_x = np.array([[0, 1], 
                            [1, 0]])
        identity = np.eye(2)
        
        H_init = np.zeros((2**n, 2**n))
        
        for i in range(n):
            op = np.array([1]) 
            for k in range(n):
                if k == i:
                    op = np.kron(op, sigma_x)
                else:
                    op = np.kron(op, identity)
            
            H_init -= op
            
        return H_init
    def simulate_evolution(self, ising_problem, n, nb_eigenvalues):
        """
        Simule l'évolution du système D-Wave.
        """
        # 1. Construction des matrices initiales et finales
        H_init = self.build_Hinit(n)
        H_final = self.build_Hfinal(ising_problem, n)
        
        # Récupération du schedule
        A_s = self.annealing_schedule['A']
        B_s = self.annealing_schedule['B']
        
        history_eigenvalues = []
        
        # 2. Boucle sur chaque fraction de temps s
        for a, b in zip(A_s, B_s):
            # 3. Calcul de l'Hamiltonien H(s)
            H_s = (a * H_init) + (b * H_final)
            
            # 4. Diagonalisation avec numpy (eigh est optimisé pour les matrices symétriques/hermitiennes)
            # w contient les valeurs propres, v contient les vecteurs propres
            w, v = np.linalg.eigh(H_s)
            
            # 5. On récupère les nb_eigenvalues plus petites valeurs propres
            # eigh renvoie par défaut les valeurs triées par ordre croissant
            lowest_eigenvals = w[:nb_eigenvalues]
            history_eigenvalues.append(lowest_eigenvals)
            
        # Le sujet demande de vérifier que la plus petite valeur propre de la dernière étape
        # correspond à la solution optimale du problème Ising.
        # Vous pourrez le vérifier en analysant le dernier élément de v (vecteurs propres).
            
        return history_eigenvalues