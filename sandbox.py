with open("file.txt", "r") as file:
    """
    Reads and prints the entire contents of a text file.

    This code opens a file named 'file.txt' in read mode, reads all its contents
    into memory, and then prints the contents to the console. The file is automatically
    closed when the with block exits, ensuring proper resource management.

    Note: This approach loads the entire file into memory, which may not be suitable
    for very large files.
    """
    # Read the file and print the content
    contents = file.read()

    print(contents)