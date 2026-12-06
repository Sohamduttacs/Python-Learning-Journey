S=input("Enter Stentence : ")
s=" "
for i in S.split():
    if i not in s:
        s=s+i+" "
print(s)
    