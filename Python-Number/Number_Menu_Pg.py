ch=int(input("Enter a choice (1-2)"))

s=0
match ch:
    case 1:
        n=int(input("Enter a number : "))
        t=n 
       
        while n>0:
            f=1
            r=n%10
            for i in range(2,r+1):
                f=f*i
            s=s+f
            print(s)
            n=n//10
        if s==t:
            print(s,"Yes")
        else:
            print(f,"No")
    case 2:
        n=int(input("Enter a number : "))
        s=n*n
        if str(s).endswith(str(n)):
             print("Yes")
        else:
            print("No")
    case _:
        print("Invalid Choice")
