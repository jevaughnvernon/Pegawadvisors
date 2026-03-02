def handle_objection(text: str) -> str:
    responses = {
        "busy": "No problem! I can schedule a callback at a time that works for you.",
        "too expensive": "I understand, let's focus on value and see if we can find a solution within your budget.",
        "need to think": "Absolutely, let's pick a time to discuss this further."
    }
    for key, resp in responses.items():
        if key in text.lower():
            return resp
    return "Thanks for sharing!"