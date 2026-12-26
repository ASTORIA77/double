from collections import deque

class Queue:
    def __init__(self):
        self._items=deque()

    def enqueue(self,x):
        self._items.append(x)

    def dequeue(self):
        if not self._items:
            raise IndexError("队空")
        return self._items.pop()

    def is_empty(self):
        return len(self._items)==0

    def __len__(self):
        return len(self._items)