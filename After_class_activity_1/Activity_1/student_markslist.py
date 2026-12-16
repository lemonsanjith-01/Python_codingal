name = input(str('Whats your name?'))
nothing = []
print(nothing)
marks = [84, 75, 91, 85, 66, 78]
print("Student Marks:", marks)
sample_marks = [10, 20, 33] * 2
print("Repeated Sample Marks:", sample_marks)
print("Number of marks given in:", len(marks))
print("First mark:", marks[0])
print("Last mark:", marks[-1])
first_three_marks = marks[0:3]
print("The first three marks:", first_three_marks)
reversed_marks = marks[::-1]
print("Reversed Marks for those who need to now that?", reversed_marks)
def match_marks(mark_list):
    count = 0
    matched_marks = []
    for mark in mark_list:
        mark_text = str(mark)
        if len(mark_text) > 1 and mark_text[0] == mark_text[-1]:
            count += 1
            matched_marks.append(mark)
    print("Marks with first and last digit same:", matched_marks)
    return count
same_digit_count = match_marks([88, 72, 99, 65, 77])
print("Number of matching marks:", same_digit_count)
total = 0
for mark in marks:
    total += mark
average = total / len(marks)
print("Sum of marks:", total)
print("Average marks:", average)
marks.sort()
print("Smallest mark is:", marks[0])
print("Largest mark is:", marks[-1])
print(name, 'mark is:', marks[-2])
print("STUDENT MARKS LIST ANALYZER")
print("Sorted Marks:", marks)
print("Total Marks:", total)
print("Average Marks:", average)
print("Lowest Mark:", marks[0])
print("Highest Mark:", marks[-1])
