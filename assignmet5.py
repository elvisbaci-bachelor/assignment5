students = [
    ["Elvis", 95],
    ["Ana", 72],
    ["Mark", 88],
    ["Sara", 91],
    ["John", 64]
]

for i in range(len(students)):
    for j in range(i + 1, len(students)):
        if students[i][1] < students[j][1]:
            temp = students[i]
            students[i] = students[j]
            students[j] = temp

# Print result
for student in students:
    print(student[0], "-", student[1])
##############################################################

students = [
    ["Elvis", 95],
    ["Ana", 82],
    ["Mark", 88],
    ["Sara", 91]
]

highest_score = students[0][1]
top_student = students[0][0]

for student in students:
    if student[1] > highest_score:
        highest_score = student[1]
        top_student = student[0]

print("Congratulations!", top_student)
print("Highest score:", highest_score)
################################################################

numbers = [5, 10, 15, 20, 25]

user_number = int(input("Enter a number: "))

found = False

for i in range(len(numbers)):
    if numbers[i] == user_number:
        print("Number found at index:", i)
        found = True
        break

if not found:
    print("Number not in list")
##################################################################

numbers = [1, 2, 2, 3, 4, 4, 5, 1]

unique_list = []

for num in numbers:
    if num not in unique_list:
        unique_list.append(num)

print("List without duplicates:", unique_list)
##################################################################
import random

# Generate lottery numbers
lottery_numbers = random.sample(range(1, 50), 6)

user_numbers = []

print("Enter 6 numbers between 1 and 49:")

for i in range(6):
    num = int(input("Number " + str(i + 1) + ": "))
    user_numbers.append(num)

correct = 0

for num in user_numbers:
    if num in lottery_numbers:
        correct += 1

# Points system
if correct == 1:
    points = 1
elif correct == 2:
    points = 2
elif correct == 3:
    points = 4
elif correct == 4:
    points = 8
elif correct == 5:
    points = 16
elif correct == 6:
    points = 32
else:
    points = 0

print("Lottery numbers:", lottery_numbers)
print("Your numbers:", user_numbers)
print("Correct numbers:", correct)
print("Points earned:", points)
