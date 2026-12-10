from functions.run_python_file import run_python_file

tests = [
    ("main.py", None),
    ("main.py", ["3 + 5"]),
    ("tests.py", None),
    ("../main.py", None),
    ("nonexistent.py", None),
    ("lorem.txt", None),
]

for path, args in tests:
    label = f"'{path}'" + (f" with args {args}" if args else "")
    print(f"Result for {label}:")
    print(run_python_file("calculator", path, args))
    print()
