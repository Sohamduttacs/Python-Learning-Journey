def employee(**kwargs):
    for key,value in kwargs.items():
        print(key,":",value)

emp={"id":101,"name":"Rahul","salary":25000}
employee(**emp)