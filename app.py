#app.py - tiny sanity check application
# Why: this file verifies the Python runtime and simple dependency.
import sys # WHY: we want to show which interpreter is running
from datetime import datetime # WHY: quick standard-library check for imports

def main():
    # WHY: central entrypoint is good practice for scripts and later testability
    print("Running app.py")
    # WHY: show the python executable path for debuggin environment issues
    print("Python executable:", sys.executable)
    # WHY: cehck curren datetime to confirm program flow works
    print("Now:", datetime.now().isoformat())

if __name__ == "__main__":
    # WHY: this ensures the script runs only when executed directly
    main()

    