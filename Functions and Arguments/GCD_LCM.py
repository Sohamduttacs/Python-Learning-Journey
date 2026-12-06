def lcm(a,b):
    c=max(a,b)
    while True:
        if c%a==0 and c%b==0:
            return c
        else:
            c=c+1
a=int(input("Enter first number : "))
b=int(input("Enter first number : "))
print("LCM :",lcm(a,b))
print("HCF :",(a*b)//lcm(a,b))