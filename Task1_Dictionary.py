marks = {
    "Arun": 85,
    "Bala": 90,
    "charan": 75,
    "Divya": 95,

}

print("Student Names:", marks.keys())

print("Student Marks:", marks.values())

print("Total Students:", len(marks))

highest = max(marks, key=marks.get)
print("Highest Mark Student:", highest)
print("Highest Mark:", marks[highest])
total = sum(marks.values())
average = total / len(marks)

print("Total Marks:", total)
print("Average Marks:", average)


