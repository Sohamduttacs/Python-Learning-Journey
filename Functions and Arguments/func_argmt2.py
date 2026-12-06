def student(**kwargs):
    for key,value in kwargs.items():
        print(key,":",value)
student(name="Rahul",age=20,course="BCA",marks=85)