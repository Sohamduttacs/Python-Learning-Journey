M=[]
for i in range(0,3):
    r=[]
    for j in range(0,3):
        n=int(input("Enter the number "))
        r.append(n)
    M.append(r)
print(M)
M1=[]
for i in range(0,3):
    for j in range(i+1,3):
        M[i][j],M[j][i]=M[j][i],M[i][j]
    M[i][0],M[i][2]=M[i][2],M[i][0]
print(M)
