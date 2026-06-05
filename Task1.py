
output = ""

# Task 1.1
name = input("What is your name? ")
age = input("How old are you? ")
marks  = input("What did you score? ")

# Task 1.2
if int(age) >= 18:
    output = f"{name} is an adult."
    print(output)
else:
    output = f"{name} is a minor."
    print(output)
# Task1.3
if int(marks) >= 90:
    output = "Grade A"
elif int(marks) >= 75:
    output = "Grade B"
elif int(marks) >= 50:
    output = "Grade C"
else:
    output = "Fail"


# match marks:
#     case marks if int(marks) >= 90:
#         output ="Grade A"
#     case marks if int(marks) >= 75:
#         output = "Grade B"
#     case marks if int(marks) >= 50:
#         output = "Grade C"
#     case _:
#         output = "Fail"
   


print("===================================")
print(output)
print("===================================")