import concurrent.futures
def exhaustive_search(problem, opt_type='max'):
    best_sol = None
    best_cost = float('-inf') if opt_type == 'max' else float('inf')
    for sol in problem.generate_complete_search_space():
        cost = problem.eval(sol)

        if opt_type == 'max' and cost > best_cost:
            best_cost = cost
            best_sol = sol
        elif opt_type == 'min' and cost < best_cost:
            best_cost = cost
            best_sol = sol

    return best_sol, best_cost

def parallel_exhaustive_search(problem, opt_type='max'):
    solutions = list(problem.generate_complete_search_space())
    with concurrent.futures.ProcessPoolExecutor() as executor:
        costs = list(executor.map(problem.eval, solutions))

    if opt_type == 'max':
        best_cost = max(costs)
    else:
        best_cost = min(costs)

    best_sol = solutions[costs.index(best_cost)]
    return best_sol, best_cost