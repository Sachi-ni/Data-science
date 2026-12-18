import numpy as np
import matplotlib.pyplot as plt
np.random.seed(100)

def plot(x,y, y_hat):
    plt.plot(x,y, 'b.')
    if y_hat is not None:
        plt.plot(x,y_hat,'r*')
    plt.title('Data')
    plt.xlabel('x')
    plt.ylabel('y')
    plt.show()
    
m=20 #no.of data points
n = 1 #no.of features

x = np.random.randn(m,n)
y = 2*x + 1 + 0.3*np.random.randn(m,n)
X = np.append(x, np.ones([m,1]), axis=1)
#print(x.shape, y.shape, X.shape)

#z = np.dot(a,b) #Dot product of two arrays a and b 
#Y = np.linalg.inv(X) #inverse a matrix X

Y = X.T #Transpose of a martix

Q = np.dot(np.linalg.inv(np.dot(Y,X)),Y)

theta = np.dot(Q,y)
print("theta=",theta)

y_hat = np.dot(X, theta)
plot(x,y,y_hat)

MSE = np.mean((y-y_hat)**2)
print("MSE:",MSE) 
