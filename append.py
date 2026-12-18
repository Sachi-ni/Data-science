import numpy as np
import matplotlib.pyplot as plt

def plot(x,y):
    plt.scatter(x,y)
    plt.title('Data')
    plt.xlabel('x')
    plt.ylabel('y')
    plt.show()
    
m=20 #no.of data points
n = 1 #no.of features

x = np.random.randn(m,n)
y = 2*x + 1 + 0.3*np.random.randn(m,n)
X = np.append(x, np.ones([m,1]), axis=1)
print(x.shape, y.shape, X.shape)
