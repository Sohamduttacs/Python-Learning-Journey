from functools import reduce
a=[2,3,4,1,6,7]
mul=reduce(lambda x,y: x*y,a)
print(mul)

x=(2,1,5,4,6,3)
avg=sum(x)/len(x)
y=filter(lambda a: a>avg,x)
print("Average : ",avg)
print("Numbers greater thean average : ",list(y))

names=["Rahul","Priyanka","Amita","Debrup","Ramanai"]
y=filter(lambda x: len(x)>5,names)
print(list(y))

words=["radar","hello","madam","apple","level","python","sys","anwesha"]
fil=filter(lambda n: n[0]==n[-1],words)
print(list(fil))