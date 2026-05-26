import json
import os

MEMORY_FILE = "memory.json"


def initialize_memory():
    if not os.path.exists(MEMORY_FILE):
        default_memory = {
            "conversation_summary": "",
            "previous_results": [],
            "uploaded_assets": {
                "csv_loaded": False,
                "pdf_loaded": False
            }
        }

        with open(MEMORY_FILE, "w") as f:
            json.dump(default_memory, f, indent=4)


def load_memory():
    initialize_memory()

    with open(MEMORY_FILE, "r") as f:
        return json.load(f)


def save_memory(memory):
    with open(MEMORY_FILE, "w") as f:
        json.dump(memory, f, indent=4)


def update_uploaded_assets(csv_loaded=False, pdf_loaded=False):
    memory = load_memory()

    if csv_loaded:
        memory["uploaded_assets"]["csv_loaded"] = True

    if pdf_loaded:
        memory["uploaded_assets"]["pdf_loaded"] = True

    save_memory(memory)


def add_result(user_query, response):
    memory = load_memory()

    memory["previous_results"].append({
        "query": user_query,
        "response": response
    })

    # keep only last 10
    memory["previous_results"] = memory["previous_results"][-10:]

    save_memory(memory)


def get_memory_context():
    memory = load_memory()

    summary = memory["conversation_summary"]

    previous = "\n".join([
        f"User: {item['query']}\nAssistant: {item['response']}"
        for item in memory["previous_results"]
    ])

    assets = memory["uploaded_assets"]

    context = f"""
Conversation Summary:
{summary}

Previous Interactions:
{previous}

Uploaded Assets:
CSV Loaded: {assets['csv_loaded']}
PDF Loaded: {assets['pdf_loaded']}
"""

    return context


def clear_memory():
    default_memory = {
        "conversation_summary": "",
        "previous_results": [],
        "uploaded_assets": {
            "csv_loaded": False,
            "pdf_loaded": False
        }
    }

    save_memory(default_memory)