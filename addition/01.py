import sqlite3
conn=sqlite3.connect(":memory:")
cur=conn.cursor()

cur.execute("CREATE TABLE customers (id INTEGER, name TEXT, city TEXT, country TEXT, age INTEGER)")

cur.execute("INSERT INTO customers VALUES (1,'张三','London','UK',30)")
cur.execute("INSERT INTO customers VALUES (2,'李四','Beijing','China',28)")
cur.execute("INSERT INTO customers VALUES (3,'王五','Shenzhen','China',29)")

cur.execute("SELECT city,name FROM customers")
print(cur.fetchall())

conn.close()

# 第一遍：LEGB——变量查找顺序（局部→嵌套→全局→内置）
x="全局"

def show():
    x='局部'
    print(x)

show()
print(x)

# 第二遍：嵌套函数——内层往上找（Enclosing嵌套作用域）
def outer():
    y="外层"
    def inner():
        print(y)
    inner()

outer()

# 第三遍：闭包——内层函数“记住”外层变量，即使外层已返回
def make_multiplier(n):
    def multiply(x):
        return n*x
    return multiply

times3=make_multiplier(3)
times5=make_multiplier(5)
print(times3(4))
print(times5(5))

# 第四遍：nonlocal——内层要改外层变量，需要声明nonlocal
def counter():
    count=0
    def add():
        nonlocal count
        count+=1
        return count
    return add

c=counter()
print(c())
print(c())
print(c())

# 第五遍：global——函数里改“全局”变量要声明global
total=0

def bump():
    global total
    total+=1

bump()
bump()
print(total)

# 第六遍：经典闭包陷阱——循环里的闭包要用默认参数“钉住”值
funcs=[]
for i in range(3):
    funcs.append(lambda x,i=i:x+i)
print(list(f(10) for f in funcs))


