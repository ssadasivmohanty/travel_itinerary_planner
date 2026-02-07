from pathlib import Path
import json

def load_itinerary_prompt() -> dict :
    prompt_path = Path(__file__).parent / "prompts" / "itinerary_prompt.json"
    if not prompt_path.exists():
        raise FileNotFoundError(f"Prompt file not found at {prompt_path}")
    
    with open(prompt_path, 'r', encoding='utf-8') as f:
        try:
            prompt_data = json.load(f)
        except json.JSONDecodeError as e:
            raise ValueError(f"Error decoding JSON from {prompt_path}: {e}")
    
    return prompt_data

def valiidate_inputs(destination:str, budget:str, travellers:int, days:int) -> tuple[bool, str]:
    if not destination or not isinstance(destination, str):
        return False, "Invalid destination. It must be a non-empty string."
    
    if not budget or not isinstance(budget, str):
        return False, "Invalid budget. It must be a non-empty string."
    
    if not isinstance(travellers, int) or travellers <= 0:
        return False, "Invalid number of travellers. It must be a positive integer."
    
    if not isinstance(days, int) or days <= 0:
        return False, "Invalid number of days. It must be a positive integer."
    
    return True, "All inputs are valid."

def build_itinerary_prompt(destination:str, budget:str, travellers:int, days:int) -> str:
    prompt_data = load_itinerary_prompt()
    system_prompt = prompt_data.get("system_instruction", "")
    prompt_template = prompt_data.get("user_prompt_template", "")
    
    if not prompt_template:
        raise ValueError("Prompt template is missing in the itinerary_prompt.json file.")
    
    prompt = system_prompt +"\n\n" +prompt_template.format(
        destination=destination,
        budget=budget,
        travellers=travellers,
        days=days
    )
    
    return prompt