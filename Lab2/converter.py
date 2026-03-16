import numpy as np
import math

def knapsack_to_qubo(weights, values, max_weight, penalty=None):
    n = len(weights)
    num_slack = math.floor(math.log2(max_weight)) + 1
    slack_weights = [2**i for i in range(num_slack)]
    
    total_vars = n + num_slack
    Q = np.zeros((total_vars, total_vars))
    if penalty is None:
        penalty = max(values) + 1 
    for i in range(n):
        Q[i][i] = -values[i] + penalty * (weights[i]**2 - 2 * max_weight * weights[i])
    for k in range(num_slack):
        idx = n + k
        s_k = slack_weights[k]
        Q[idx][idx] = penalty * (s_k**2 - 2 * max_weight * s_k)
    for i in range(n):
        for j in range(i + 1, n):
            Q[i][j] = 2 * penalty * weights[i] * weights[j]
    for i in range(n):
        for k in range(num_slack):
            j = n + k
            Q[i][j] = 2 * penalty * weights[i] * slack_weights[k]
    for k in range(num_slack):
        for l in range(k + 1, num_slack):
            i = n + k
            j = n + l
            Q[i][j] = 2 * penalty * slack_weights[k] * slack_weights[l]
    offset = penalty * (max_weight**2)
            
    return Q, offset