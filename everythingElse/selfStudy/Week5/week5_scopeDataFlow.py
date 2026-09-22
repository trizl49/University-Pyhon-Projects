def count_passes(marks):
    pass_count = 0
    for mark in marks:
        if mark >= 50:
            pass_count = pass_count + 1
    return pass_count

student_marks = [72, 48, 65, 50]
result = count_passes(student_marks)
print("Passes:", result) 