import sqlite3
conn=sqlite3.connect(":memory:")
cur=conn.cursor()
cur.execute("CREATE TABLE customers (id INTEGER,name TEXT,city TEXT,country TEXT,age INTEGER)")
cur.executemany("INSERT INTO customers VALUES (?,?,?,?,?)",[
    (1,'张三','London','UK',30),(2,'李四','Berlin','Germany',22),
    (3,'王五','Paris','France',25),(4,'赵六','London','UK',28),
    (5,'钱七','Beijing','China',35),(6,'孙八','Berlin','Germany',24),
])

cur.execute("SELECT name,city FROM customers WHERE city='London'")
print(cur.fetchall())

conn.close()

# 第一遍：*args收位置参数成元组
def add_all(*args):
    print(args)
    return sum(args)

print(add_all(1,2,3))
print(add_all(1,2,3))

# 第二遍：**kwargs收关键字参数成字典
def show_info(**kwargs):
    print(kwargs)
    for k,v in kwargs.items():
        print(f"{k}：{v}")

show_info(name="张三",age=30,city="北京")

# 第三遍：二者一起用——位置参数、*args、**kwargs的顺序
def order(food,*drinks,**options):
    print("主食",food)
    print("饮料",drinks)
    print("选项",options)

order("汉堡","可乐","雪碧",dine_in=True,takeout=False)

# 第四遍：解包——*拆列表，**拆字典
nums=[1,2,3]
print(*nums)

info={"name":"李四","age":22}

def greet(name,age):
    print(f"{name}今年{age}")

greet(**info)

# 第五遍：转发参数——包装函数原样透传
def log_call(func):
    def wrapper(*args,**kwargs):
        print("调用参数：",args,kwargs)
        return func(*args,**kwargs)
    return wrapper

@log_call
def add(a,b):
    return a+b

print(add(1,2))

