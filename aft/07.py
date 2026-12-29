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

num_feat,num_classes=2,3
W=torch.normal(0,0.01,(num_feat,num_classes),requires_grad=True)
b=torch.zeros(num_classes,requires_grad=True)

def net(X):
    return softmax(X@W+b)

lr,num_epochs=0.1,100
for epoch in range(num_epochs):
    l=cross_entropy(net(X),y)
    l.backward()
    with torch.no_grad():
        W-=lr*W.grad
        b-=lr*b.grad
        W.grad.zero_()
        b.grad.zero_()
    if epoch%20==0:
        pred=net(X).argmax(dim=1)
        acc=(pred==y).float().mean()
        print(f"epoch {epoch},loss {l:.4f}, acc {acc:.4f}")