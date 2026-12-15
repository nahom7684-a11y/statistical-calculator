def calculate_mean(marks):

    total = 0

    for mark in marks:
        total = total + mark

    mean = total / len(marks)

    return mean
def calculate_total(marks):
    
    total = 0

    for mark in marks:
        total = total + mark

    return total
def calculate_highest(marks):
    highest = marks[0]

    for mark in marks:
        if mark > highest:
            highest = mark
    return highest
def calculate_lowest(marks):
    lowest = marks[0]

    for mark in marks:
        if mark < lowest:
            lowest = mark
    return lowest
def count_passed(marks):
    passed=0
    failed=0
    for mark in marks:
        if mark>=50:
            passed=passed + 1
        else:
            failed=failed + 1
    return passed,failed
def calculate_median(marks):
    marks.sort()
    if len(marks) % 2 == 1:
        median = marks[len(marks) // 2]
    else:
        middle1 = marks[len(marks) // 2 - 1]
        middle2 = marks[len(marks) // 2]
        median = (middle1 + middle2) / 2
    return median
def calculate_mode(marks):
    highest_frequency = 0
    modes = []

    for mark in marks:
        frequency = marks.count(mark)

        if frequency > highest_frequency:
            highest_frequency = frequency
            modes = [mark]

        elif frequency == highest_frequency:
            if mark not in modes:
                modes.append(mark)

    if len(modes) == 1:
        return modes[0]
    else:
        return "No unique mode"
def calculate_variance(marks):
    mean = calculate_mean(marks)
    squared_total = 0
    for mark in marks:
        difference = mark - mean
        squared_total += difference ** 2
    variance = squared_total / len(marks)
    return variance
def calculate_standard_deviation(marks):
    variance = calculate_variance(marks)
    standard_deviation = variance ** 0.5
    return standard_deviation
def calculate_grades(marks):
    grades = []
    for mark in marks:
        if mark >= 90:
            grades.append('A')
        elif mark >= 80:
            grades.append('B')
        elif mark >= 70:
            grades.append('C')
        elif mark >=50:
            grades.append('D')
        else:
            grades.append('F')
    return grades