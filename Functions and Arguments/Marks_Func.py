def marks_calculate(marks):
    tot=marks["Python"]+marks["Java"]+marks["sql"]
    avg=tot/3
    print("Total Marks : ",tot)
    print("Average Marks : ",avg)
stud_marks={"Python":85,"Java":90,"sql":80}
marks_calculate(stud_marks)