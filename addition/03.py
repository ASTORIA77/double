# 第一遍：lambda无名函数
double=lambda x:x*2
print(double(5))
print((lambda a,b:a+b)(3,4))

# 第2遍：sorted的key传规则
users=[
    {"name":"张三","age":30},
    {"name":"李四","age":22},
    {"name":"王五","age":25},
]
by_age=sorted(users,key=lambda u:u["age"])
print(by_age)
by_name=sorted(users,key=lambda u:u["age"])
print(by_name)

# 第3遍：map——对每个元素套函数
nums=[1,2,3,4]
squared=list(map(lambda x:x**2,nums))
print(squared)

# 第4遍：filter——按条件过滤
even=list(filter(lambda x:x%2==0,nums))
print(even)

# 第5遍：函数作为返回值（工厂）
def make_adder(n):
    return lambda x:x+n

add5=make_adder(5)
add10=make_adder(10)
print(add5(3))
print(add10(4))

# 第6遍：综合——链式处理
data=[1,2,3,4,5,6]
result=list(map(lambda x:x*10,filter(lambda x:x%2==0,data)))
print(result)

import sqlite3
conn=sqlite3.connect(":memory:")
cur=conn.cursor()
cur.execute("CREATE TABLE customers (id INTEGER, name TEXT, city TEXT, country TEXT, age INTEGER)")
cur.executemany("INSERT INTO customers VALUES (?,?,?,?,?)",[
    (1,"张三","London","UK",30),
    (2,"李四","Berlin","Germany",22),
    (3,"王五","Paris","France",25),
    (4,"赵六","London","UK",28),
    (5,"钱七","Beijing","China",35),
    (6,"孙八","Berlin","Germany",24),                                                                                                         
])

cur.execute("SELECT name,country FROM customers WHERE country='Germany' AND city LIKE 'B%'")
print(cur.fetchall())

conn.close()