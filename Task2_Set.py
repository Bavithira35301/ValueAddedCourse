student_ids = {101, 102, 103, 101, 104, 102, 105}

print("Student IDs:", student_ids)

print("Number of Unique Student IDs:", len(student_ids))

student_ids.add(106)
print("After Adding New ID:", student_ids)

student_ids.remove(104)
print("After Removing ID:", student_ids)

print("Is ID 103 Present?", 103 in student_ids)