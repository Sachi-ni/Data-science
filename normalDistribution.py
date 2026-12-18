import numpy as np
import matplotlib.pyplot as plt

def plot(x,y):
    plt.scatter(x,y)
    plt.title('Data')
    plt.xlabel('x')
    plt.ylabel('y')
    plt.show()
    
m=20
x = np.random.randn(m,1)
y = 2*x + 1 + 0.3*np.random.randn(m,1)
plot(x,y)
