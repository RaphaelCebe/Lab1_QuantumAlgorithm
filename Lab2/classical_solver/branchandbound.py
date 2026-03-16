class BranchAndBound:
    def __init__(self, weights, values, max_weight):
        self.max_weight = max_weight
        self.n = len(weights)
        self.items = []
        
        for i in range(self.n):
            self.items.append({
                'id': i, 
                'p': values[i], 
                'w': weights[i], 
                'd': values[i] / weights[i] if weights[i] > 0 else 0 
            })
            
        self.items.sort(key=lambda x: x['d'], reverse=True)

        self.best_value = 0
        self.best_solution = []

    def _calculate_bound(self, level, current_weight, current_value):
        if current_weight >= self.max_weight:
            return 0
        
        bound_value = current_value
        total_weight = current_weight
        j = level

        while j < self.n and total_weight + self.items[j]['w'] <= self.max_weight:
            total_weight += self.items[j]['w']
            bound_value += self.items[j]['p']
            j += 1

        if j < self.n:
            remaining_weight = self.max_weight - total_weight
            bound_value += remaining_weight * self.items[j]['d']

        return bound_value

    def _explore(self, level, current_weight, current_value, current_selection):
        if current_weight > self.max_weight:
            return

        if current_value > self.best_value:
            self.best_value = current_value
            self.best_solution = list(current_selection)

        if level == self.n:
            return

        bound = self._calculate_bound(level, current_weight, current_value)
        if bound <= self.best_value:
            return

        current_selection.append(self.items[level]['id'])
        self._explore(
            level + 1, 
            current_weight + self.items[level]['w'], 
            current_value + self.items[level]['p'], 
            current_selection
        )
        current_selection.pop() # Backtracking (on retire l'objet pour tester l'autre branche)

        self._explore(level + 1, current_weight, current_value, current_selection)

    def solve(self):
        self._explore(0, 0, 0, [])
        return self.best_value, self.best_solution

if __name__ == "__main__":
    
    W_max = 8
    poiddur = [2, 3, 6, 4, 5, 8, 4]
    prixdur = [5, 8, 11, 9, 12, 17, 8]

    solver = BranchAndBound(weights=poiddur, values=prixdur, max_weight=W_max)
    meilleure_valeur, objets_selectionnes = solver.solve()

    print(meilleure_valeur)
    print(objets_selectionnes)