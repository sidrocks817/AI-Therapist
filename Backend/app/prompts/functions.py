switch_to_therapy_function = {
        "name": "switch_to_therapy",
        "description": "Switch to a specific therapy once identified from user input",
        "parameters": {
            "type": "object",
            "properties": {
                "therapy": {
                    "type": "string",
                    "enum": ["cbt", "mindfulness", "psychodynamic therapy", "sfbt",],
                    "description" : "The chosen therapy technique to switch to"
                },
                "client_name":{
                    "type":"string", 
                    "description": "Name of the client"
                },
                "personal_details":{
                    "type" : "object",
                    "properties":{
                        "age": {"type": "integer"},
                        "sex":{"type":"string", "enum" : ["male","female","other"]},
                        "occupation":{"type":"string"},
                        "relationship_status": {"type":"string", "enum": ["single", "in a relationship", "married", "divorced", "widowed"]},
                    },
                    "required" : ["age","sex","occupation","relationship_status"],
                    "additionalProperties" : False
                },
                "session_notes": {
                    "type" : "string",
                    "description" : "Summary of the conversation and issues shared"
                },
                "reasoning" : {
                    "type" : "string",
                    "description" : "Reasoning for the choice of therapy"
                },
            },
            "required": ["therapy","client_name", "session_notes","reasoning","personal_details"],
            "additionalProperties" : False
        },

        "strict" : True,
    }
