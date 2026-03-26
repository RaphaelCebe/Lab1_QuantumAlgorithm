import random

def random_search(problem, num_iterations=100, opt_type='max'):
    search_space = list(problem.generate_complete_search_space())

    if not search_space:
        raise ValueError("The search space is empty.")

    if opt_type not in ['max', 'min']:
        raise ValueError("opt_type must be either 'max' or 'min'.")

    best_sol = None
    best_cost = float('-inf') if opt_type == 'max' else float('inf')

    for _ in range(num_iterations):
        sol = random.choice(search_space)
        cost = problem.eval(sol)

        if opt_type == 'max':
            if cost > best_cost:
                best_cost = cost
                best_sol = sol
        else:
            if cost < best_cost:
                best_cost = cost
                best_sol = sol

    return best_sol, best_cost
