s=input("Enter a sentence : ")
a=s[0]
c=1
b=""
for i in range(1,len(s)):
    if a==s[i]:
        c+=1
        a=s[i]
    else:
        b=b+a+str(c)
        a=s[i]
        c=1
b=b+a+str(c)        
print(b)