class SeqList:
    def __init__(self):
        self._data=[]

    def append(self,x):
        self._data.append(x)

    def get(self,i):
        if not 0<=i<len(self._data):
            raise IndexError("下标越界")

    def add(self,i,x):
        if not 0<=i<len(self._data):
            raise IndexError("下标越界")
        self._data.append(None)
        for k in range(len(self._data)-1,i,-1):
            self._data[k]=self._data[k-1]
        self._data[i]=x

    def remove(self,i):
        if not 0<=i<len(self._data):
            raise IndexError("下标越界")
        x=self._data[i]
        for k in range(i,len(self._data)-1):
            self._data[k]=self._data[k+1]
        self._data.pop()
        return self._data[x]

    def __len__(self):
        return len(self._data)

    def __str__(self):
        return str(self._data)