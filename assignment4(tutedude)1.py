# Writing data
with open("output.txt", "w") as file:
    data = input("Enter text to write to the file: ")
    file.write(data + "\n")

print("Data successfully written to output.txt.")

# Appending data
with open("output.txt", "a") as file:
    additional_data = input("Enter additional text to append: ")
    file.write(additional_data + "\n")

print("Data successfully appended.")

# Reading final content
with open("output.txt", "r") as file:
    print("\nFinal content of output.txt:")
    print(file.read(), end="")