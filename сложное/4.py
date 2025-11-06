import matplotlib.pyplot as plt
import numpy as np

def plot_parabola():
    x = np.linspace(-10, 10)
    y = x ** 2
    
    plt.figure(figsize=(10, 6))
    plt.plot(x, y, 'r', linewidth=2, label='y = x²')
    plt.xlabel('x')
    plt.ylabel('y')
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.axhline(y=0, color='k', linewidth=0.5)
    plt.axvline(x=0, color='k', linewidth=0.5)
    plt.show()
plot_parabola()
