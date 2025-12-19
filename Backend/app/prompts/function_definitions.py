import json
from enum import Enum

# with open('generic_system_prompt.md','r') as f:
#     generic_system_prompt = f.read()

with open('C:\\Users\\Siddharth\\OneDrive\\Desktop\\Documents\\Therapist\\Backend\\app\\prompts\\CBT_Prompt.md', encoding = 'utf-8') as f:
    cbt_prompt = f.read()
    
with open('C:\\Users\\Siddharth\\OneDrive\\Desktop\\Documents\\Therapist\\Backend\\app\\prompts\\mindfulness_prompt.md', encoding = 'utf-8') as f:
    mindfulness_prompt = f.read()

with open('C:\\Users\\Siddharth\\OneDrive\\Desktop\\Documents\\Therapist\\Backend\\app\\prompts\\psychodynamic.md', encoding = 'utf-8', mode='r') as f:
    psychodynamic_prompt = f.read()

with open('C:\\Users\\Siddharth\\OneDrive\\Desktop\\Documents\\Therapist\\Backend\\app\\prompts\\sfbt_prompt.md', encoding = 'utf-8', mode = 'r') as f:
    sfbt_prompt = f.read()

#helper function to generate dynamic system prompt 
def generate_system_prompt(system_prompt_template : str, client_name: str, session_notes: str, reasoning: str, personal_details: dict = None, client_history : list = None) -> str:
    '''
    Returns dynamic system prompt given the prompt template and input parameters'''
    system_prompt = system_prompt_template.replace("{name}", client_name)
    system_prompt = system_prompt.replace("{session_notes}", session_notes)
    system_prompt = system_prompt.replace("{client_history}", json.dumps(client_history) if client_history else "No previous session notes available")
    system_prompt = system_prompt.replace("{reasoning}", reasoning)
    if personal_details:
        system_prompt = system_prompt.replace(
            "{personal_details}",
             f'''
            "Age" : {personal_details.get('age','unknown')}
            "Sex" : {personal_details.get('sex','unknown')}
            "Occupation" : {personal_details.get('occupation','unknown')}
            "Relationship Status" : {personal_details.get('relationship_status','unknown')}
            '''
        )
    else:
        system_prompt = system_prompt.replace("personal_details", "unknown")

    return system_prompt

class TherapyType(str, Enum):
    CBT = "cbt"
    MINDFULNESS = "mindfulness"
    PSYCHODYNAMIC = "psychodynamic therapy"
    SFBT = "sfbt"

system_prompt_templates = {
    TherapyType.CBT: cbt_prompt,
    TherapyType.MINDFULNESS: mindfulness_prompt,
    TherapyType.PSYCHODYNAMIC: psychodynamic_prompt,
    TherapyType.SFBT: sfbt_prompt
}

def switch_to_therapy(therapy : str, client_name : str, session_notes : str, reasoning : str, personal_details : dict = None, client_history : list = None ) -> str:
    """
    Returns system prompt of the specific type
    
    """

    if therapy not in TherapyType._member_map_.values():
        return "Invalid Therapy Type. Supported types are : CBT, mindfulness, psychodynamic therapy, sfbt"

    system_prompt_template = system_prompt_templates[therapy]
    return generate_system_prompt(
        system_prompt_template=system_prompt_template,
        client_name=client_name,
        session_notes= session_notes,
        reasoning=reasoning,
        personal_details=personal_details,
        client_history=client_history
    )

def generate_summary_prompt(
        session_history
):
    with open(r"C:\Users\Siddharth\OneDrive\Desktop\Documents\Therapist\Backend\app\prompts\summary_system_prompt", 'r') as f:
        system_prompt = f.read()

    conversation = []
    for message in session_history:
        if message["role"] == "user":
            conversation.append(f"Client: {message['content']}")
        elif message["role"] == "assistant":
            conversation.append(f"Therapist: {message['content']}")

    conversation = "\n".join(conversation)

    user_prompt = f"Summarize the following therapy session: {conversation}"

    return {
        "system_prompt" : system_prompt,
        "user_prompt" : user_prompt
    }





    
