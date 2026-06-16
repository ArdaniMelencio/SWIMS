import os

def load_style(filename: str) -> str:
    try:
        current_dir = os.path.dirname(os.path.abspath(__file__))
        full_path = os.path.normpath(os.path.join(current_dir, "..", "styles", filename))
        with open(full_path, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        print(f"Error: Could not find '{filename}' at path: {full_path}")
        return ""
    except Exception as e:
        print(f"Error: Failed. Reason: {e}")
        return ""