def calculate_Sum(n):
    if n==0:
        return 0
    return n+ calculate_Sum(n-1)
result=calculate_Sum(6)
print("Sum = ",result)