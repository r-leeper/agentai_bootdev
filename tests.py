from functions.get_file_content import get_file_content
from functions.get_files_info import get_files_info
from functions.write_file import write_file
from functions.run_python import run_python_file


'''
print("\n----------------------------------")
print("---- get_files_info.py tests ----")
print("----------------------------------\n")

print("Result for current directory:")
print(get_files_info("calculator", "."))

print("Result for 'pkg' directory:")
print(get_files_info("calculator", "pkg"))

print("Result for '/bin' directory:")
print(get_files_info("calculator", "/bin"))

print("Result for '../' directory:")
print(get_files_info("calculator", "../"))

print("\n----------------------------------")
print("---- get_file_content.py tests ----")
print("----------------------------------\n")

print(get_file_content("calculator", "lorem.txt"))

print('Result for "main.py":')
print(get_file_content("calculator", "main.py"))

print('Result for "pkg/calculator.py":')
print(get_file_content("calculator", "pkg/calculator.py"))

print('Result for "/bin/cat":')
print(get_file_content("calculator", "/bin/cat"))

print('Result for "does_not_exist.py":')
print(get_file_content("calculator", "pkg/does_not_exist.py"))

print("\n----------------------------------")
print("---- write_file.py tests ----")
print("----------------------------------\n")

print("Result for overwriting lorem.txt file")
print(write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum"))

print("Result for writing new file")
print(write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))

print("Result for writing to restricted directory")
print(write_file("calculator", "/tmp/temp.txt", "this should not be allowed"))

print("\n----------------------------------")
print("---- run_python_file.py tests ----")
print("----------------------------------\n")

print("Result of main.py with no arguments:")
print(run_python_file("calculator", "main.py"))

print("Result of main.py with one argument:")
print(run_python_file("calculator", "main.py", "3 + 5"))

print("Result of tests.py:")
print(run_python_file("calculator", "tests.py"))

print("Result of directory without permissions:")
print(run_python_file("calculator", "../main.py"))

print("Result of non existing file:")
print(run_python_file("calculator", "nonexistent.py"))
'''

