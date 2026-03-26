import random

def local_search(problem, initial_sol=None, max_steps=100, opt_type='min'):
    if opt_type not in ['max', 'min']:
        raise ValueError("opt_type must be either 'max' or 'min'.")

    if initial_sol is None:
        search_space = list(problem.generate_complete_search_space())
        if not search_space:
            raise ValueError("The search space is empty.")
        current_sol = random.choice(search_space)
    else:
        current_sol = initial_sol.copy()

    current_cost = problem.eval(current_sol)

    for _ in range(max_steps):
        neighbor = problem.gen_neighbor_sol(current_sol)
        neighbor_cost = problem.eval(neighbor)

        improving = (
            (opt_type == 'min' and neighbor_cost < current_cost) or
            (opt_type == 'max' and neighbor_cost > current_cost)
        )

        if improving:
            current_sol = neighbor
            current_cost = neighbor_cost
        else:
            break

    return current_sol, current_cost
