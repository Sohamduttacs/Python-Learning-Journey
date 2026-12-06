n=int(input("Enter a number : "))
L=eval(input("Enter elements :"))
s=c=0
c1=0
for i in range(0,len(L)-2):
    s=s+L[i]+L[i+1]
    c1=c1+1
    if s==n:
        s=0
        if c1>c:
            c=c1
print(c)

     
