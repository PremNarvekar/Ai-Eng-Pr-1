import json
from pathlib import Path

history_file = Path("history.json")

def load_history():
    if not history_file.exists():
        return []

    try:
    
        with open(history_file, "r") as file:
           return json.load(file)
        
    except json.JSONDecodeError:
        return []
    
def save_history(history):
    with open(history_file,"w") as file:

        json.dump(
            history,
            file,
            indent=4
        )
