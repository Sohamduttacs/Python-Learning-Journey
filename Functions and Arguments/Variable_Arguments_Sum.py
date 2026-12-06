#args stores value as tuple
def addition(*args):
    total = 0
    for num in args:
        total+=num
    print("Sum=",total)
addition(10,20)
addition(10,20,30)
addition(10,20,30,40,50)