from functions.run_python_file import run_python_file

if __name__ == "__main__":
    print("Running calculator usage instructions:")
    print(run_python_file("calculator", "main.py"))
    print("\nRun the calculator with arguments 3 and 5:")
    print(run_python_file("calculator", "main.py", ["3 + 5"]))
    print("\nRunning calculator's tests:")
    print(run_python_file("calculator", "tests.py"))
    print("\nReturning an error")
    print(run_python_file("calculator", "../main.py"))
    print("\nReturning an error")
    print(run_python_file("calculator", "nonexistent.py"))
    print("\nReturning an error")
    print(run_python_file("calculator", "lorem.txt"))