import math
res=lambda x,y:x+y
result=res(8,9)
print("Addition = ",result)

find=lambda no:"Even" if no%2==0 else "Odd"
print(find(10))
print(find(11))

max_no=lambda x,y,z:max(x,y,z)
print(max_no(7,9,4))

s_max=lambda x,y,z:x if max(x,y,z)>x and x>y else y if max(x,y,z)>y and x<y else z
print(s_max(1,4,2))

ps=lambda x:"Perfect Square" if math.sqrt(x)==int(math.sqrt(x)) else "Not Perfect Square"
print(ps(5))

sq=lambda x: x*x
print(sq(8))

n=lambda x: "Positive" if x>0 else "Negative" if x<0 else "Zero"
print(n(2))

f=lambda x: "Yes" if x>99 and x<1000 else "No"
print(f(554))

C=lambda S: "Vowel" if S in 'aeiouAEIOU' else "Consonant"
print(C("E"))
