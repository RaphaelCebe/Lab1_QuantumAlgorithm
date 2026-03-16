# TODO 17: Create a new class KnapsackProblem which can be used to create the Knapsack problem.
#         Add a method is_feasible checking that a solution is feasible before evaluating its cost.
#         Add a method eval which returns the solution to a given instance
# Create a toy instance and check that your code is working as expected.

# TODO 17: Classe KnapsackProblem
class KnapsackProblem:
    def __init__(self, prices, weights, max_weight):
        self.prices = prices
        self.weights = weights
        self.max_weight = max_weight
        self.n_items = len(prices)

    def is_feasible(self, solution):
        total_weight = 0
        for i in range(self.n_items):
            x_i = solution.get(f'x_{i}', 0)
            total_weight += self.weights[i] * x_i
        return total_weight <= self.max_weight

    def eval(self, solution):
        if not self.is_feasible(solution):
            print("Solution non réalisable (dépassement de poids) !")
            return 0
        total_value = 0
        for i in range(self.n_items):
            x_i = solution.get(f'x_{i}', 0)
            total_value += self.prices[i] * x_i
        return total_value

print("\n--- Test KnapsackProblem ---")
prices_toy = [10, 15, 40]
weights_toy = [1, 2, 3]
W_toy = 4

knapsack = KnapsackProblem(prices_toy, weights_toy, W_toy)
# Test 1 : Solution valide (On prend l'objet 0 et l'objet 2 -> Poids = 1+3=4)
sol_valid = {'x_0': 1, 'x_1': 0, 'x_2': 1}
print(f"Solution valide {sol_valid}:")
print("Est réalisable ?", knapsack.is_feasible(sol_valid))
print("Valeur totale :", knapsack.eval(sol_valid))

# Test 2 : Solution non valide (On prend tout -> Poids = 1+2+3=6 > 4)
sol_invalid = {'x_0': 1, 'x_1': 1, 'x_2': 1}
print(f"\nSolution invalide {sol_invalid}:")
print("Est réalisable ?", knapsack.is_feasible(sol_invalid))
print("Valeur totale :", knapsack.eval(sol_invalid))