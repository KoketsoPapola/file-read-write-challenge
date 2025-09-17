# Error Handling Lab
# Prompt user for a filename and handle errors if it can't be read

filename = input("Enter a filename to read: ")

try:
    with open(filename, "r") as f:
        print("File content:\n")
        print(f.read())
except FileNotFoundError:
    print(f"Error: File '{filename}' not found!")
except PermissionError:
    print(f"Error: Permission denied to read '{filename}'!")
except Exception as e:
    print(f"An unexpected error occurred: {e}")
