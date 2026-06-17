# Student Data Organizer
# Menu-Driven Program

def generate_triangle():
    while True:
        try:
            rows = int(input("Enter the number of rows for the triangle: "))

            if rows <= 0:
                print("Error: Number of rows must be greater than 0.")
                continue

            print("\nGenerated Right-Angled Triangle:")
            for i in range(1, rows + 1):
                for j in range(i):
                    print("*", end=" ")
                print()

            break

        except ValueError:
            print("Error: Please enter a valid integer.")


def analyze_numbers():
    while True:
        try:
            start = int(input("Enter the start of the range: "))
            end = int(input("Enter the end of the range: "))

            if end <= start:
                print("Error: End value must be greater than start value.")
                continue

            odd_numbers = []
            even_numbers = []
            total_sum = 0

            for num in range(start, end + 1):
                total_sum += num

                if num % 2 == 0:
                    even_numbers.append(num)
                else:
                    odd_numbers.append(num)

            print("\nNumber Analysis Results")
            print("-" * 30)
            print("Odd Numbers :", odd_numbers)
            print("Even Numbers:", even_numbers)
            print("Sum of all numbers:", total_sum)

            break

        except ValueError:
            print("Error: Please enter valid integers.")


def display_menu():
    print("\n===== Student Data Organizer =====")
    print("1. Generate Right-Angled Triangle Pattern")
    print("2. Analyze a Range of Numbers")
    print("3. Exit")


def main():
    print("Welcome to the Student Data Organizer!")
    print("This program can:")
    print("- Generate a right-angled triangle pattern")
    print("- Analyze a range of numbers")
    print("- Exit the program safely")

    while True:
        display_menu()

        choice = input("Enter your choice (1-3): ")

        if choice == "1":
            generate_triangle()

        elif choice == "2":
            analyze_numbers()

        elif choice == "3":
            print("\nThank you for using the Student Data Organizer!")
            print("Exiting program... Goodbye!")
            break

        else:
            print("Error: Invalid choice. Please select 1, 2, or 3.")


# Run the program
main()
