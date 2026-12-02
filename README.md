# pytheOS
A CLI in Python to download Distros/Operating System in a simple way in a json structured source system.

### Usage:
```
python3 pytheos.py <name> <version> <arch> [--output <new_name>]
```

### Example of how to download a Distro to the exact location where the Python code was:
```
python3 pytheos.py debian 13 amd64
```

### Saveing to another location:
```
python3 pytheos.py debian 13 amd64 --output ~/debian13.iso
```