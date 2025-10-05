def write_to_file(filename):
    #  Take user input and write it to the file
    user_input = input("Enter text to write to the file: ")
    with open(filename, 'w') as file:
        file.write(user_input + '\n')
    print("Data written to file successfully.\n")

def append_to_file(filename):
    #  Take additional input and append it to the file
    additional_input = input("Enter additional text to append: ")
    with open(filename, 'a') as file:
        file.write(additional_input + '\n')
    print("Data appended to file successfully.\n")

def read_file(filename):
    # Read and display the final content of the file
    print("Final content of output.txt:")
    with open(filename, 'r') as file:
        for line in file:
            print(line.strip())


if __name__ == "__main__":
    filename = "output.txt"
    write_to_file(filename)
    append_to_file(filename)
    read_file(filename)