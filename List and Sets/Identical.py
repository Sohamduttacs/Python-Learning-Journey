a=eval(input("Enter a list 1: "))
b=eval(input("Enter a list 2: "))
c=0
for i in a:
    if i in b:
        c+=1    
if a==b:
    print("Both lists are absolute identical")
elif c==len(a) and c==len(b):
    print("Both lists are identical") 
else:
    print("The lists are not identical")
