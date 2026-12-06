def match_element(arr1,arr2):
    res=[]
    for i in arr1:
        if i in arr2 and i not in res:
            res.append(i)
    return res
lt1=[5,8,9,4,3,10]
lt2=[9,2,7,3,12,5]
print(match_element(lt1,lt2))