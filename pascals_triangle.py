def fact(a):
    f=1
    if a>0:
        for i in range(1,a+1):
            f*=i
    return f
rows=int(input())
for x in range(1,rows+1):
    for y in range(1,x+1):
        c=fact(x-1)//(fact(y-1)*(fact(x-y)))
        print(c,end=" ")
    print(" ")