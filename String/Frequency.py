S=input("Enter a Sentence : ")
S=S.lower()
st=S.split()
c=0
s=set(S.split())
print(s)
for i in s:
    c=st.count(i)
    print(i," : ",c)