import torch

def synthetic_data(w,b,num_examples):
    X=torch.normal(0,1,(num_examples,len(w)))
    y=X@w+b
    y+=torch.normal(0,0.01,y.shape)
    return X,y.reshape(-1,1)

true_w=torch.tensor([2.0,-3.4])
true_b=4.2
X,y=synthetic_data(true_w,true_b,1000)
print(X.shape,y.shape)

def linreg(X,w,b):
    return X@w+b

def squared_loss(y_hat,y):
    return (y_hat-y)**2/2

import random
def data_iter(batch_size,X,y):
    idx=list(range(len(X)))
    random.shuffle(idx)
    for i in range(0,len(X),batch_size):
        batch=torch.tensor(idx[i:i+batch_size])
        yield X[batch],y[batch]

def sgd(params,lr,batch_size):
    with torch.no_grad():
        for p in params:
            p-=lr*p.grad/batch_size
            p.grad.zero_()

w=torch.normal(0,0.01,(2,1),requires_grad=True)
b=torch.zeros(1,requires_grad=True)
lr,num_epochs,batch_size=0.03,3,10

for epoch in range(num_epochs):
    for Xb,yb in data_iter(batch_size,X,y):
        l=squared_loss(linreg(Xb,w,b),yb)
        l.sum().backward()
        sgd([w,b],lr,batch_size)
    with torch.no_grad():
        train_l=squared_loss(linreg(X,w,b),y).mean()
    print(f'epoch {epoch+1},loss {train_l:.6f}')

print('w学成了',w.reshape(-1).tolist(),'真实是',true_w.tolist())