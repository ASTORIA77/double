def factorial(n):
    if n==1:
        return 1
    return n*factorial(n-1)

print(factorial(5)) 

class Node:
    def __init__(self,val):
        self.val=val
        self.next=None

def length(node):
    if node is None:
        return 0
    return 1+length(node.next)

head=Node(1)
head.next=Node(2)
head.next.next=Node(3)
print(length(head))


def factorial(n):
    if n==1:
        return 1
    return n*factorial(n-1)

print(factorial(5))

class Node:
    def __init__(self,val):
        self.val=val
        self.next=None

def length(node):
    if node is None:
        return 0
    return 1+length(node.next)

head=Node(1)
head.next=Node(2)
head.next.next=Node(3)
print(length(head))