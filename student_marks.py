maths = float(input("Enter Mathematics marks: "))
python_mark = float(input("Enter Python marks: "))
chemistry = float(input("Enter Chemistry marks: "))

total = maths + python_mark + chemistry
average = total / 3

if average >= 80:
    grade = "Grade A"
elif average >= 60:
    grade = "Grade B"
else:
    grade = "Grade C"

print(f"\nTotal Marks: {total:.2f}")
print(f"Average Marks: {average:.2f}")
print(f"Grade: {grade}")
