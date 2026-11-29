students = {}

while True:
    print("\n1. Add student")
    print("2. Show report")
    print("3. Quit")
    choice = input("Choose (1-3): ")

    if choice == "1":
        name = input("Student name: ")
        marks = []
        for subject in ["Maths", "Science", "English"]:
            mark = int(input(subject + " marks (0-100): "))
            marks.append(mark)
        students[name] = marks
        print("Saved")

    elif choice == "2":
        for name in students:
            marks = students[name]
            total = sum(marks)
            average = total / len(marks)

            if average >= 90:
                grade = "A"
            elif average >= 75:
                grade = "B"
            elif average >= 60:
                grade = "C"
            elif average >= 40:
                grade = "D"
            else:
                grade = "F"

            print(name, "- Total:", total, "- Average:", round(average, 1), "- Grade:", grade)

    elif choice == "3":
        print("Bye!")
        break

    else:
        print("Please choose 1, 2 or 3")