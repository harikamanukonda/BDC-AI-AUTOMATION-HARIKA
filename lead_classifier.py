from openai_handler import generate_response

def classify_lead(inquiry: str) -> dict:
    prompt = f"""
    Classify the following customer inquiry into one of these categories:
    - Sales
    - Service/Maintenance
    - Trade-In / Equity
    - General Inquiry

    Also suggest a short response message.

    Inquiry: "{inquiry}"
    """
    print(f'prompt: {prompt}')
    response = generate_response(prompt)
    return {"inquiry": inquiry, "classification": response}
