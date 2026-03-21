import json

def serialize_sentence(row, target_col, task_description):
    """Format A — Plain English sentence"""
    features = {k: v for k, v in row.items() if k != target_col}
    sentence = ", ".join([f"{k.replace(chr(95), ' ')} is {v}" 
                          for k, v in features.items()])
    return f"{sentence}. {task_description}"

def serialize_json(row, target_col, task_description):
    """Format B — JSON"""
    features = {k: v for k, v in row.items() if k != target_col}
    features = {k: (int(v) if hasattr(v, "item") else v) 
                for k, v in features.items()}
    return f"{json.dumps(features)}. {task_description}"

def serialize_markdown(row, target_col, task_description):
    """Format C — Markdown table"""
    features = {k: v for k, v in row.items() if k != target_col}
    headers = " | ".join(features.keys())
    values  = " | ".join(str(v) for v in features.values())
    return f"| {headers} |\n| {values} |\n{task_description}"

task_descriptions = {
    "adult": "Does this person earn more than 50K per year? Answer Yes or No.",
    "heart": "Does this patient have heart disease? Answer Yes or No.",
    "bank":  "Will this customer subscribe to a term deposit? Answer Yes or No."
}
