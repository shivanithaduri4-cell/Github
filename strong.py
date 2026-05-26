n=int(input("enter a number"))
s=0
t=n

while t>0:
    d=t%10
    f=1
    for i in range(1,d+1):
        f*=i
    s+=f
    t//=10

print("Strong" if s==n else "Not Strong")