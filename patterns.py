"""increasing number
1
12
123

n=3
for i in range(1,n+1):
    for j in range(1,i+1):
        print(j,end="")
    print()


decreasing number
123
12
1

n=3
for i in range(n,0,-1):
    for j in range(1,i+1):
        print(j,end="")
    print()

Repeated Number Pattern
1
22
333

n=3
for i in range(1,n+1):
    for j in range(1,i+1):
        print(i,end="")
    print()
 
Floyd's Triangle
1
23
456

n=3
num=1
for i in range(1,n+1):
    for j in range(1,i+1):
        print(num,end="")
        num=num+1
    print()

Reverse Number Pattern
321
21
1
n=3
for i in range(n,0,-1):
    for j in range(i,0,-1):
        print(j,end="")
    print()
"""
