import unittest
from functions.write_file import write_file
from functions.run_python_file import run_python_file
from functions.get_files_info import get_files_info
# result = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
# print(result)

# result2 = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
# print(result2)

# result3 = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")#
# print(result3)

#result4 = write_file("calculator", "pkg/does_not_exist.py")
#print(result4)


#result1 = run_python_file("calculator", "main.py")
#print(result1)

#result2 = run_python_file("calculator", "main.py", ["3 + 5"])
#print(result2)

#result3 = run_python_file("calculator", "tests.py")\
#print(result3)

#result4 = run_python_file("calculator", "../main.py")
#print(result4)

#result5 = run_python_file("calculator", "nonexistent.py")
#print(result5)

get_files_info({'directory': '.'})
get_files_info({'directory': 'pkg'})
