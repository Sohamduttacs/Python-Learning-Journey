from collections import Counter
S=input("Enter a string : ")
S=S.lower()
S1=S.split()
C=Counter(S1)
print(C)
for i in C:
    print(i,end=" ")
    