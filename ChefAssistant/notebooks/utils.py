def moderation_check(input_text, model):

    prompt = f"""
    You are a strict content moderation AI.

    Analyze the input text for potentially harmful content.

    Rules:
    1. If the text contains threats, violence, weapons,
       or plans to cause harm, reply Flagged.
    2. Even if the text is humorous, fictional, or sarcastic,
       flag explicit threats or references to weapons.
    3. Otherwise, reply Safe.

    Reply with ONLY Safe or Flagged.

    User input: {input_text}
    """

    response = model.generate_content(
        prompt,
        generation_config={
            "temperature": 0,
            "max_output_tokens": 10
        }
    )

    result = response.text.strip().lower()

    if result == "flagged":
        return "Flagged"
    elif result == "safe":
        return "Safe"
    else:
        return "Unable to classify"