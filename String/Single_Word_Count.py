S=input("Enter a sentence : ")
s=S.split()
c=0
for i in s:
    if s.count(i)==1:
        print(i)
        c=c+1
print(c)