
from statistics_functions import calculate_mean, calculate_total, calculate_highest, calculate_lowest, count_passed, calculate_median, calculate_mode, calculate_variance, calculate_standard_deviation, calculate_grades

while True:
    try:
        number_of_students = int(input("How many students? "))

        if number_of_students > 0:
            break
        else:
            print("Please enter at least one student!")

    except ValueError:
        print("Please enter a valid whole number!")

marks = []

for i in range(number_of_students):
    while True:
        try:
            mark = float(input("Enter student mark: "))

            if 0 <= mark <= 100:
                marks.append(mark)
                break
            else:
                print("Invalid mark! Enter a mark between 0 and 100.")

        except ValueError:
            print("Please enter a valid number!")

total = calculate_total(marks)
marks.sort()
mean = calculate_mean(marks)
highest = calculate_highest(marks)
lowest = calculate_lowest(marks)
passed, failed = count_passed(marks)
variance = calculate_variance(marks)
standard_deviation = calculate_standard_deviation(marks)
median = calculate_median(marks)
mode = calculate_mode(marks)
grades = calculate_grades(marks)

while True:
    print("\n===== STATISTICAL CALCULATOR =====")
    print("1. Display all results")
    print("2. Display mean")
    print("3. Display median")
    print("4. Display mode")
    print("5. Display grades")
    print("6. Exit")

    try:
        choice = int(input("Enter your choice: "))

        if choice == 1:
            print("Student marks:", marks)
            print("Mean mark:", mean)
            print("Total marks:", total)
            print("Highest mark:", highest)
            print("Lowest mark:", lowest)
            print("Number of students passed:", passed)
            print("Number of students failed:", failed)
            print("Median mark:", median)
            print("Mode mark:", mode)
            print("Variance:", variance)
            print("Standard deviation:", standard_deviation)
            print("Student grades:", grades)

        elif choice == 2:
            print("Mean mark:", mean)

        elif choice == 3:
            print("Median mark:", median)

        elif choice == 4:
            print("Mode mark:", mode)

        elif choice == 5:
            print("Student grades:", grades)

        elif choice == 6:
            print("Exiting calculator...")
            break

        else:
            print("Invalid choice! Please select 1-6.")

    except ValueError:
        print("Please enter a valid menu number!")
