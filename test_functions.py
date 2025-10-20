from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.write_file import write_file
from functions.run_python_file import run_python_file

def main(): 
    working_directory = "calculator"

    # Test get_files_info function. 
    # root_contents = get_files_info(working_directory)
    # print(root_contents)
    # pkg_contents = get_files_info(working_directory, "pkg")
    # print(pkg_contents)
    # error_contents = get_files_info(working_directory, "/bin")
    # print(error_contents)
    # up_contents = get_files_info(working_directory, "../")
    # print(up_contents)

    # Test get_file_content function.
    # lorem_content = get_file_content(working_directory, "lorem.txt")
    # print(lorem_content)
    # main_content = get_file_content(working_directory, "main.py")
    # print(main_content)
    # pkg_calculator_content = get_file_content(working_directory, "pkg/calculator.py")
    # print(pkg_calculator_content)
    # not_existing_content = get_file_content(working_directory, "pkg/not_existing.txt")
    # print(not_existing_content)
    # error_content = get_file_content(working_directory, "/bin/cat")
    # print(error_content)

    # Test write_file function.
    # write_file(working_directory, "test.txt", "Hello, world!")
    # print(write_file(working_directory, "lorem.txt", "Hello, world!"))
    # print(write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))
    # print(write_file("calculator", "bin/tmp.txt", "lorem ipsum dolor sit amet"))

    # Test run_python_file function.
    print(run_python_file(working_directory, "main.py", ["3 + 5"]))
    # print(run_python_file(working_directory, "tests.py"))
    # print(run_python_file(working_directory, "../main.py"))
    # print(run_python_file(working_directory, "nonexistence.py"))


if __name__ == "__main__":
    main()