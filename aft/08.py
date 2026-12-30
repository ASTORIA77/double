import torch

def make_data(n_per_class=200):
    X,y=[],[]
    centers=[(-2.0,-2.0),(2.0,-2.0),(0.0,3.0)]
    for c,(cx,cy) in enumerate(centers):
        for _ in range(n_per_class):
            X.append([cx+torch.randn(1).item()*0.6,
                      cy+torch.randn(1).item()*0.6])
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

num_hidden=8
w1=torch.normal(0,0.01,(2,num_hidden),requires_grad=True)
b1=torch.zeros(num_hidden,requires_grad=True)
w2=torch.normal(0,0.01,(num_hidden,3),requires_grad=True)
b2=torch.zeros(3,requires_grad=True)

def relu(x):
    return torch.clamp(x,min=0)

def net(X):
    H=relu(X@w1+b1)
    return softmax(H@w2+b2)

params=[w1,b1,w2,b2]
lr,num_epochs=0.1,200
for epoch in range(num_epochs):
    l=cross_entropy(net(X),y)
    l.backward()
    with torch.no_grad():
        for p in params:
            p-=lr*p.grad
            p.grad.zero_()
    if epoch%40==0:
        acc=(net(X).argmax(dim=1)==y).float().mean()
        print(f'epoch {epoch}, loss {l:.4f}, acc {acc:.4f}')