# task 5
student = {
    "name":"Alice",
    "age":56,
    "marks":89
}

print(student)
# task 5.1
student.update({"marks":95})
print(student)
# task 5.2
student.update({"grade":"A"})
print(student)
# task 5.3
for key,value in student.items():
    print(f"{key}: {value}")