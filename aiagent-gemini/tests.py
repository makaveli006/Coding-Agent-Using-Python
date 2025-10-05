# from functions.get_files_info import get_files_info
# from functions.get_file_content import get_file_content
# from functions.write_file import write_file
from functions.run_python import run_python_file

# get_files_info
# def main():
#     working_dir = "calculator"
#     root_contents = get_files_info(working_dir)
#     print(root_contents)

#     pkg_contents = get_files_info(working_dir, "pkg")
#     print(pkg_contents)

#     pkg_contents = get_files_info(working_dir, "/bin")
#     print(pkg_contents)

#     pkg_contents = get_files_info(working_dir, "../")
#     print(pkg_contents)

# main()


# def main():
#     working_dir = 'calculator'
#     print(get_file_content(working_dir, "lorem.txt"))
#     print(get_file_content("calculator", "main.py"))
#     print(get_file_content("calculator", "pkg/calculator.py"))
#     print(get_file_content("calculator", "/bin/cat")) # (this should return an error string)
#     print(get_file_content("calculator", "pkg/does_not_exist.py")) # (this should return an error string)
    
# main()



# def main():
#     working_dir = 'calculator'
    # print(write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum"))
    # print(write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))
    # print(write_file("calculator", "/tmp/temp.txt", "this should not be allowed"))
    
    

def main():
    working_dir = 'calculator'
    print(run_python_file(working_dir, "main.py"))
main()