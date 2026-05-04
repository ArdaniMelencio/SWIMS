# SWIMS
SWIMS: A Scalable Warehouse Inventory Management System

## For Developers
To start developing, follow these commands

### Index
1. [[# Git|Git Tutorial]]
2. [[# Python|Python Tutorial]]

### Git
1. Create Directory
```bash
mkdir /path/to/SWIMS     # create a folder
cd /path/to/SWIMS        # enter it
```
2. Initialize git
```bash
git init
git branch -M main
```
3. Connect to this repo
```bash
git remote add origin https://github.com/ArdaniMelencio/SWIMS
git pull origin main
```

Once connected to the repository, make sure to separate into a features/{branch} when developing.

For developing backend: `features/backend/{featuretype}` 
For developing frontend: `features/frontend/{featuretype}`

### Python
1. Create virtualenv on directory
```bash
cd /path/to/SWIMS
python3 -m venv .venv
```
2. Install requirements
```bash
# Windows
.venv/Scripts/activate.bat
# Unix
source .venv/bin/activate
python -m ensurepip     # if pip isn't installed yet
pip install -r requirements.txt
```
