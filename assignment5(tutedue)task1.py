# Creating a dictionary of student marks
student_marks = {
    "alice": 85,
    "bob": 90,
    "charlie": 78,
    "david": 92
}
# Loop
while True:
 # Asking the user to enter a student's name
    name = input("\nEnter the student's name (or type stop to exit): ")

# Checking exit condition
    if name.lower() == "stop":
        print("Program terminated.")
        break
# Converting input into lowercase
    name = name.lower()
# Checking whether the student exists
    if name in student_marks:
        print(f"{name}'s marks: {student_marks[name]}")
    else:
        print("Student not found.")
