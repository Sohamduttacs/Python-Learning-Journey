
Perfect_Square=(i for i in range(100)
                    if i**(1/3)==int(i**(1/3)))
#print(list(Perfect_Square))
for i in Perfect_Square:
    print(i)