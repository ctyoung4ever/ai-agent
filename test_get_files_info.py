from functions.get_files_info import get_files_info


def show(label, result):
    # Listings are indented 2 spaces, error messages 4, to match the expected output
    indent = "    " if result.startswith("Error:") else "  "
    print(f"Result for {label}:")
    for line in result.splitlines():
        print(indent + line)
    print()


show("current directory", get_files_info("calculator", "."))
show("'pkg' directory", get_files_info("calculator", "pkg"))
show("'/bin' directory", get_files_info("calculator", "/bin"))
show("'../' directory", get_files_info("calculator", "../"))
