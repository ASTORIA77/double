class Node:
    def __init__(self,val):
        self.val=val
        self.next=None

class LinkedList:
    def __init__(self):
        self.head=None

    def prepend(self,val):
        node=Node(val)
        node.next=self.head
        self.head=node

    def append(self,val):
        node=Node(val)
        if self.head is None:
            self.head=node
            return
        cur=self.head
        while cur.next:
            cur=cur.next
        cur.next=node

    def get(self,i):
        cur=self.head
        for _ in range(i):
            if cur is None:
                raise IndexError("下标越界")
            cur=cur.next
        if cur is None:
            raise IndexError("下标越界")
        return cur.val

    def __str__(self):
        parts=[]
        cur=self.head
        while cur:
            parts.append(str(cur.val))
            cur=cur.next
        return "->".join(parts) if parts else "(空)"

L=LinkedList()
L.prepend(1)
L.prepend(2)
L.prepend(3)
print(L)