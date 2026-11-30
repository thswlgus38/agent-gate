import sys

name = sys.argv[1].strip() if len(sys.argv) > 1 else ""
print(f"Hello, {name or 'world'}!")
