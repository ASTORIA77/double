class Stack:
    def __init__(self):
        self._items=[]

    def push(self,x):
        self._items.append(x)

    def pop(self):
        if not self._items:
            raise IndexError("栈空")
        self._items.pop()

    def peek(self):
        if not self._items:
            raise IndexError("栈空")
        return self._items[-1]

    def is_empty(self):
        return len(self._items)==0

    def __len__(self):
        return len(self._items)


    