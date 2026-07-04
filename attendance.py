# Attendance Tracker

students = int(input("Enter number of students: "))
present = 0

for i in range(students):
    status = input(f"Student {i+1} present? (Y/N): ").upper()

    if status == "Y":
        present += 1

absent = students - present

print("\nPresent:", present)
print("Absent:", absent)