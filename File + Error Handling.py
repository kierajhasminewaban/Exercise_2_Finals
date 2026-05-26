try:
    username = input("Enter username: ")
    age = int(input("Enter age: "))

    with open("users.txt", "a") as file:
        file.write(f"{username} - {age}\n")

    print("\nUser saved successfully!")

    print("\nSaved Users:")
    with open("users.txt", "r") as file:
        print(file.read())

except ValueError:
    print("Error: Age must not contain letters.")

except FileNotFoundError:
    print("Error: File not found.")

except Exception as e:
    print("An error occurred:", e)

finally:
    print("\nSystem complete.")