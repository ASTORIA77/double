import torch

def synthetic_data(w,b,num_examples):
    X=torch.normal(0,1,(num_examples,len(w)))
    y=X@w+b
    y=y+torch.normal(0,0.01,y.shape)
    return X,y.reshape(-1,1)

true_w=torch.tensor([2.0,-3.4])
true_b=4.2
X,y=synthetic_data(true_w,true_b,1000)
print(X.shape,y.shape)

def linreg(X,w,b):
    return X@w+b

def squared_loss(y_hat,y):
    return (y_hat-y)**2/2

