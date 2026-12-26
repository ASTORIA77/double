import torch

def softmax(z):
    z=z-z.max(dim=1,keepdim=True)[0]
    e=torch.exp(z)
    return e/e.sum(dim=1,keepdim=True)

z=torch.tensor([[1.0,2.0,3.0]])
p=softmax(z)
print(p)
print(p.sum())

def cross_entropy(y_hat,y):
    return -torch.log(y_hat[range(len(y)),y]).mean()

y_hat=torch.tensor([[0.7,0.2,0.1],
                    [0.1,0.3,0.6]])
y=torch.tensor([0,2])
print(cross_entropy(y_hat,y))