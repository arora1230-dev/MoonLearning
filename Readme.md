# Moon Multi-Toolchain Python Script Error

## Project Structure

- .moon/toolchain.yml
- .moon/workspace.yml
- moon.yml
- requirements.txt
- src/script.py
- src/script2.py
- .prototools
- package.json

## Steps to Reproduce the Error

1. Run `moon r deployTask` to execute the Python script.
2. Observe the error related to the 'requests' module not being found.
   Error

   ```text
    Traceback (most recent call last):
    File "C:\UserData\Learning\Moon\tut2\src\script2.py", line 1, in <module>
    import requests
    ModuleNotFoundError: No module named 'requests'
   ```

3. Although on the other hand, running `moon r deployTask2` works fine and prints the requests version.
