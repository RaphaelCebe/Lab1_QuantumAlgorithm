import matplotlib.pyplot as plt
import numpy as np

def plot_benchmark_results(results_A, results_B):
    
    labels = ['Strat A (1 long)', 'Strat B (Multi courts)']
    data = [results_A, results_B]
    plt.figure(figsize=(10, 6))
    plt.boxplot(data, labels=labels)
    plt.ylabel("Énergie trouvée")
    plt.title("Benchmark : Run unique vs Multi-runs")
    plt.grid(True, alpha=0.3)
    plt.show()