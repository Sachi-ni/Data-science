import numpy as np
import matplotlib.pyplot as plt

np.random.seed(100)  #seed--->Reproducible purpose
#print(np.random.randn(5))
#print(np.random.randn(3))

x = np.random.randn(10,1)
print(x.shape)

m=20
x = np.random.randn(m,1)
y = 2*x + 1 + 0.3*np.random.randn(m,1)


plt.scatter(x,y)
plt.title('Data')
plt.xlabel('x')
plt.ylabel('y')
plt.show()
