# File Integration Project (Read/Write System)

def write_data():
    data = input("Enter data to store: ")
    try:
        with open("data.txt", "a") as file:
            file.write(data + "\n")
        print("Data saved successfully.")
    except Exception as e:
        print("Error writing to file:", e)


def read_data():
    try:
        with open("data.txt", "r") as file:
            content = file.read()
            if content:
                print("\n--- Stored Data ---")
                print(content)
            else:
                print("File is empty.")
    except FileNotFoundError:
        print("No file found. Please add data first.")


def main():
    while True:
        print("\n===== FILE INTEGRATION MENU =====")
        print("1. Write Data")
        print("2. Read Data")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            write_data()

        elif choice == '2':
            read_data()

        elif choice == '3':
            print("Exiting program...")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()