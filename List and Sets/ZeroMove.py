def ZeroMove(arr):
    l=0
    for r in range(len(arr)):
        if arr[r]!=0:
            arr[l],arr[r]=arr[r],arr[l]
            l+=1
            print(arr,l,r)
Arr=[3,1,0,4,5,0,6,0,2,0]
print("Original list...")
print(Arr)
print("New list...")
ZeroMove(Arr)
print(Arr)