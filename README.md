# SWIMS 🚀  
**SWIMS – A Scalable Warehouse Inventory Management System**

[![GitHub license](https://img.shields.io/github/license/ArdaniMelencio/SWIMS)](https://github.com/ArdaniMelencio/SWIMS/blob/main/LICENSE)  
[![GitHub stars](https://img.shields.io/github/stars/ArdaniMelencio/SWIMS?style=social)](https://github.com/ArdaniMelencio/SWIMS/stargazers)  
[![GitHub issues](https://img.shields.io/github/issues/ArdaniMelencio/SWIMS)](https://github.com/ArdaniMelencio/SWIMS/issues)

---  

## 📖 For Developers  

### 📚 Table of Contents  



---  

## 📁 Git Tutorial <a id="git-tutorial"></a>

> **Note** – All commands are meant to be run from a terminal (PowerShell, Bash, Zsh, etc.).

### 1️⃣ Create the project directory  

```bash
mkdir -p /path/to/SWIMS   # 👈 make the folder (‑p creates parents if needed)
cd /path/to/SWIMS          # change into it
```

### 2️⃣ Initialise the repository  

```bash
git init
git branch -M main        # rename the default branch to `main`
```

### 3️⃣ Connect to the remote  

```bash
git remote add origin https://github.com/ArdaniMelencio/SWIMS
git pull origin main      # fetch the initial commit(s)
```

### 4️⃣ Branching strategy  

| Area          | Recommended branch pattern          |
|---------------|--------------------------------------|
| **Backend**   | `features/backend/<feature-type>`    |
| **Frontend**  | `features/frontend/<feature-type>`   |

> **Tip** – Keep your feature branches short and focused; merge back to `main` via PR.

### 5️⃣ Visual workflow (Mermaid)  

```mermaid
flowchart TD
    A[Create repo folder] --> B[git init]
    B --> C[git branch -M main]
    C --> D[git remote add origin]
    D --> E[git pull origin main]
    E --> F{Start working}
    F -->|Backend| G[features/backend/...]
    F -->|Frontend| H[features/frontend/...]
    G & H --> I[Commit → PR → Merge]
    style A fill:#f9f,stroke:#333,stroke-width:2px
    style I fill:#9f9,stroke:#333,stroke-width:2px
```

---  

## 🐍 Python Tutorial <a id="python-tutorial"></a>

### 1️⃣ Create a virtual environment  

```bash
cd /path/to/SWIMS
python3 -m venv .venv      # creates a hidden .venv folder
```

### 2️⃣ Activate it  

| OS | Activation command |
|----|-------------------|
| **Windows** | `.venv\Scripts\activate.bat` |
| **Unix / macOS** | `source .venv/bin/activate` |

### 3️⃣ Ensure *pip* & install dependencies  

```bash
python -m ensurepip   # only needed the first time
pip install -r requirements.txt
```

> **Warning** – Do **not** commit the virtual‑environment folder (`.venv`). It’s listed in `.gitignore` by default.

---  

## 🗂️ Project Layout  

```
SWIMS/
├─ .git/                # Git data (auto‑generated)
├─ .venv/               # Virtual environment (ignored)
├─ backend/             # Backend code
│  ├─ api/
│  ├─ db/       
├─ frontend/            # Front‑end code
├─ requirements.txt     # Python dependencies
├─ README.md            # ← you’re reading this!
└─ docs/                # Additional documentation
```

---  

## ❓ FAQ & Tips <a id="faq--tips"></a>

| Question | Answer |
|----------|--------|
| **Do I need to run `git pull` after `git init`?** | Yes – it pulls the starter files from the remote so you’re not working on an empty repo. |
| **Can I use `conda` instead of `venv`?** | Absolutely – just replace the venv section with your preferred Conda commands. |
| **Where do I put new scripts?** | Place them under `src/backend/` or `src/frontend/` based on the stack they belong to. |
| **How do I push my feature branch?** | ```bash<br>git checkout -b features/backend/my-feature<br>git add .<br>git commit -m "feat: …"<br>git push -u origin HEAD<br>``` |

---  
