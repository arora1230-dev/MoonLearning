# Moon Multi-Toolchain Python Script Error

## Project Structure

- .moon/toolchain.yml
- .moon/workspace.yml
- moon.yml
- requirements.txt
- src/script.py
- .prototools

## Contents of Relevant Files

### .moon/toolchain.yml

```yaml
$schema: "https://moonrepo.dev/schemas/toolchain.json"

node:
  version: "18.0.0"

python:
  version: "3.11.10"
  rootVenvOnly: true
  pip:
    installArgs:
      - "-i https://artifactory.cloud.zf-world.com/artifactory/api/pypi/azp037-pypi-virtual/simple"
      - "--isolated"
```

### .moon/workspace.yml

```yaml
$schema: "https://moonrepo.dev/schemas/workspace.json"
versionConstraint: ">=1.35.0"

# No telemetry to the moon project
telemetry: false

runner:
  # Always log the command so consumers understand what's happening.
  logRunningCommand: true

# Note that projects is not mergeable, so if this is not suitable for a project, it shall
# be redefined fully.
projects:
  globs:
    - "**/*/moon.yml"
    - "."
    - "!.*/**/*/moon.yml" # No hidden folders shall be included

vcs:
  manager: "git"
  defaultBranch: "main"
  provider: other
```

### moon.yml

```yaml
id: workspace


tasks:
  deployTask:
    toolchain:
      - python
      - node
    command: python src/script.py
```

### requirements.txt

```text
requests
```

### src/script.py

```python
import requests
import subprocess

print("Python script executed successfully")
print(f"Requests version: {requests.__version__}")

node_version = subprocess.check_output(['node', '--version']).decode().strip()
print(f"Node version: {node_version}")
```

### .prototools

```text
moon = "1.41.7"
proto = "0.54.0"

[settings]
auto-install = true
```

## Steps to Reproduce the Error

1. Run `moon r deployTask` to execute the Python script.
2. Observe the error related to the 'requests' module not being found.
   Error

   ```text
    ▪▪▪▪ workspace:deployTask
    python src/script.py (in workspace)
    Traceback (most recent call last):
    File "C:\UserData\Learning\Moon\tut2\src\script.py", line 1, in <module>
    import requests
    ModuleNotFoundError: No module named 'requests'
    ▪▪▪▪ workspace:deployTask (2s 311ms)
    Error: task_runner::run_failed
   ```
