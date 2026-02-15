from functions.get_file_content import get_file_content 

if __name__ == "__main__":
    lorem_result = get_file_content("calculator", "lorem.txt")
    print(f"Lorem length: {len(lorem_result)}")
    print(f"Ends with truncation message: {lorem_result.endswith('characters]')}")

    print("Result for current directory:")
    print(get_file_content("calculator", "main.py"))

    print("Result for 'pkg' directory:")
    print(get_file_content("calculator", "pkg/calculator.py"))

    print("Result for '/bin' directory:")
    print(get_file_content("calculator", "/bin/cat"))

    print("Result for '../' directory:")
    print(get_file_content("calculator", "pkg/does_not_exist.py"))