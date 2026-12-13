print("-------Grade Calculater--------")

def calculate_grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 75:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 30:
        return "Pass"
    else:
        return "Fail"

name1 =input('Enter student name:')
marks1 = int(input('Enter marks:'))

name2 = input('Enter student name:')
marks2 = int(input('Enter marks:'))

name3 =input('Enter student name:')
marks3 = int(input('Enter marks:'))

name4 =input('Enter student name:')
marks4 = int(input('Enter marks:'))

name5 =input('Enter student name:')
marks5 = int(input('Enter marks:'))

print("--------Result---------")
print('name1', calculate_grade(marks1))
print('name2', calculate_grade(marks2))
print('name3',calculate_grade(marks3))
print('name4',calculate_grade(marks4))
print('name5',calculate_grade(marks5))
