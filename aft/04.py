import torch
from torch import nn
from torch.utils import data

def synthetic_data(w,b,num_examples):
    X=torch.normal(0,1,(num_examples,len(w)))
    y=X@w+b
    y+=torch.normal(0,0.01,y.shape)
    return X,y.reshape(-1,1)

true_w=torch.tensor([2.0,-3.4])
true_b=4.2
X,y=synthetic_data(true_w,true_b,1000)

dataset=data.TensorDataset(X,y)
loader=data.DataLoader(dataset,batch_size=10,shuffle=True)

net=nn.Linear(2,1)
net.weight.data.normal_(0,0.01)
net.bias.data.fill_(0)

loss=nn.MSELoss()
trainer=torch.optim.SGD(net.parameters(),lr=0.03)

for epoch in range(3):
    for Xb,yb in loader:
        l=loss(net(Xb),yb)
        trainer.zero_grad()
        l.backward()
        trainer.step()
    print(f"epoch {epoch+1},loss {loss(net(X),y):.6f}")

print("学到的w：",net.weight.data.tolist(),"b:",net.bias.data.tolist())

