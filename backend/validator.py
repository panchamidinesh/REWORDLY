def validate_and_clean(email_text):
    # Clean excessive whitespace
    cleaned = " ".join(email_text.split())

    # Too short check
    word_count = len(cleaned.split())
    if word_count < 5:
        return None, "too_short"

    # Already professional check
    professional_indicators = [
        "dear ", "i hope this email", "i am writing",
        "please find", "kindly", "i would like to",
        "best regards", "yours sincerely", "thank you for your time"
    ]
    text_lower = cleaned.lower()
    matches = sum(1 for p in professional_indicators if p in text_lower)
    if matches >= 3:
        return cleaned, "already_professional"

    return cleaned, "needs_rewrite"