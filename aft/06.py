import torch

def make_data(n_per_class=200):
    X,y=[],[]
    center=[(-2.0,-2.0),(2.0,-2.0),(0.0,3.0)]
    for c,(cx,cy) in enumerate(center):
        for _ in range(n_per_class):
            X.append([cx+torch.randn(1).item()*0.6,cy+torch.randn(1).item()*0.6])
            y.append(c)
    return torch.tensor(X),torch.tensor(y)

X,y=make_data()
print(X.shape,y.shape)

def softmax(z):
    z=z-z.max(dim=1,keepdim=True)[0]
    e=torch.exp(z)
    return e/e.sum(dim=1,keepdim=True)

def cross_entropy(y_hat,y):
    return -torch.log(y_hat[range(len(y)),y]).mean()

import torch

def make_data(n_per_class=200):
    X,y=[],[]
    centers=[(-2.0,-2.0),(2.0,-2.0),(0.0,3.0)]
    for c,(cx,cy) in enumerate(centers):
        for _ in range(n_per_class):
            X.append([cx+torch.randn(1).item()*0.6,cy+torch.randn(1).item()*0.6])
            y.append(c)
    return torch.tensor(X),torch.tensor(y)

X,y=make_data()
print(X.shape,y.shape)

def softmax(z):
    z=z-z.max(dim=1,keepdim=True)
    e=torch.exp(z)
    return e/e.sum(dim=1,keepdim=True)

def cross_entropy(y_hat,y):
    return -torch.log(y_hat[range(len(y)),y]).mean()

