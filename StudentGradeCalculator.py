math = float(input("Enter Math marks (0-100): "))
science = float(input("Enter Science marks (0-100): "))
english = float(input("Enter English marks (0-100): "))

if (math < 0 or math > 100) or (science < 0 or science > 100) or (english < 0 or english > 100):
    print("Invalid marks entered. Please enter marks between 0 and 100.")
else:
    total = math + science + english
    average = total / 3

    if average >= 90:
        grade = 'A'
    elif average >= 80:
        grade = 'B'
    elif average >= 70:
        grade = 'C'
    elif average >= 60:
        grade = 'D'
    else:
        grade = 'F'

    print(f"Total Marks: {total}/300")
    print(f"Average: {average:.2f}%")
    print("The grade of the student is:", grade)