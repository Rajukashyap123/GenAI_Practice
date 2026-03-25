file_path = input ("enter the path of file: ")

try:
    with open(file_path, 'r') as file:
        content=file.read()
        print("\n-- file content--\n")
        print(content)
        
except FileNotFoundError:
    print("\n Error: File not found")
except PermissionError:
    print("\n Error: Don't have permission")
    
		