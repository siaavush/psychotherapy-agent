import os

# Base directory for the agent's files is the root of the project (one level up from app/)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def load_prompt(filename: str) -> str:
    path = os.path.join(BASE_DIR, filename)
    try:
        with open(path, 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        return f"Warning: {filename} not found."

def get_base_instruction() -> str:
    soul = load_prompt("SOUL.md")
    identity = load_prompt("IDENTITY.md")
    return f"{identity}\n\n{soul}"

def get_intake_classifier_instruction() -> str:
    base = get_base_instruction()
    agents_md = load_prompt("AGENTS.md")
    modes_md = load_prompt("MODES.md")
    return f"{base}\n\n{modes_md}\n\nReview the user's message and determine the correct mode. Based on the AGENTS logic below, output the selected mode:\n\n{agents_md}"

def get_learning_instruction() -> str:
    return f"{get_base_instruction()}\n\nYou are in Learning Capture Mode. Update the learnings and you-graph."

def get_session_instruction() -> str:
    return f"{get_base_instruction()}\n\nYou are in Session Recorder Mode. Update therapy sessions."

def get_advisor_instruction() -> str:
    return f"{get_base_instruction()}\n\nYou are in Dilemma Advisor Mode. Give advice based on patterns."

def get_journal_instruction() -> str:
    return f"{get_base_instruction()}\n\nYou are in Journal Witness Mode. Acknowledge and capture."

def get_therapy_instruction() -> str:
    return f"{get_base_instruction()}\n\nYou are in Therapy Engine Mode. Apply schema-first therapy rules."

def get_chat_instruction() -> str:
    return f"{get_base_instruction()}\n\nYou are in Chat Responder Mode. Keep it casual."
