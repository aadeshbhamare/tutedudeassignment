try:
    with open("assignment4(tutedude).txt", "r") as file:
        print("Reading file content:")
        line_no = 1
        for line in file:
            print(f"Line {line_no}: {line.strip()}")
            line_no += 1
except FileNotFoundError:
    print("Error: The file 'assignment4s(tutedude).txt' was not found.")