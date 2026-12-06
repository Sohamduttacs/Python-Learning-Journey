from collections import Counter
def counter(s):
    c=Counter(s)
    S=" "
    for i in c:
        S=S+i+str(c[i])
    return S
s=input("Enter a string ")
print(counter(s))