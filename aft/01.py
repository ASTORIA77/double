import torch

x=torch.arange(12,dtype=torch.float32)
print(x.shape)
print(x.numel())

X=x.reshape(3,4)
print(X)

a=torch.tensor(3.0,requires_grad=True)
y=a**2
y.backward()
print(a.grad)
