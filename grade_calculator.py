# Function to calculate grade
def calculate_grade(marks):
    if 90 <= marks <= 100:
        return "A", "Excellent work! Keep it up!"
    elif 80 <= marks <= 89:
        return "B", "Great job! You are doing well!"
    elif 70 <= marks <= 79:
        return "C", "Good effort! Keep improving!"
    elif 60 <= marks <= 69:
        return "D", "You passed. Try to do better next time!"
    else:
        return "F", "Don't give up! Work harder and try again!"

# Main program
while True:
    try:
        name = input("Enter student name: ")
        marks = int(input("Enter marks (0-100): "))

        if 0 <= marks <= 100:
            grade, message = calculate_grade(marks)
            print(f"\nStudent Name: {name}")
            print(f"Marks: {marks}")
            print(f"Grade: {grade}")
            print(message)
            break
        else:
            print("Invalid marks! Please enter between 0 and 100.")

    except ValueError:
        print("Invalid input! Please enter numbers only.")