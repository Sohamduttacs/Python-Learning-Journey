L=eval(input("Enter numbers"))
n=int(input("Enter a number"))
for i in range(0,len(L)):
    for j in range(i,len(L)):
        if(L[i]+L[j])==n:
            print(L[i],L[j])