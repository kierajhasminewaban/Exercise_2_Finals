filename = "notes.txt"

try:
    note1 = input("Enter Short Note/Message: ")
    with open(filename, "w") as file:
        file.write(note1 + "\n")

    print("Note/Message saved successfully")
    
except Exception as e:
    print("Error while writing to file:", e)

try:
    print("Reading File Content: \n")
    with open(filename, "r") as file: 
        contents = file.read()

    print(contents)
    
except FileNotFoundError:
    print("Error: File not Found!")

try:
    note2 = input("Enter Another Note/Message: ")
    with open(filename, "a") as file:
        file.write(note2 + "\n")

    print("\nAdded Note Appended Successfully")


    print("Updated File Content: \n")
    with open(filename, "r") as file:
        print(file.read())

except Exception as e:
    print("Error while appending to file:", e)