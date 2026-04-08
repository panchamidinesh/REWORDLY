def rule_based_classify(email_text):
    issues = []
    text_lower = email_text.lower()

    # Greeting check
    greetings = ["dear", "hello", "hi ", "good morning", "good afternoon"]
    if not any(text_lower.startswith(g) for g in greetings):
        issues.append("missing_greeting")

    # Aggressive language
    aggressive_words = ["asap", "immediately", "right now", "you need to", "you must", "why haven't"]
    if any(word in text_lower for word in aggressive_words):
        issues.append("aggressive_tone")

    # Too casual
    casual_words = ["hey", "gonna", "wanna", "stuff", "kinda", "yeah", "nope", "lol", "tbh"]
    if any(word in text_lower for word in casual_words):
        issues.append("too_casual")

    # Too short / vague
    if len(email_text.strip().split()) < 15:
        issues.append("too_vague")

    # No sign-off
    signoffs = ["regards", "sincerely", "thanks", "thank you", "best", "cheers"]
    if not any(word in text_lower for word in signoffs):
        issues.append("missing_signoff")

    return issues


def format_issues_for_prompt(issues):
    issue_descriptions = {
        "missing_greeting":  "The email has no proper greeting.",
        "aggressive_tone":   "The email uses aggressive or demanding language.",
        "too_casual":        "The email is too casual or informal.",
        "too_vague":         "The email is too short or lacks enough detail.",
        "missing_signoff":   "The email has no polite sign-off."
    }

    if not issues:
        return "No major tone issues detected by rules. Apply general professional polish."

    return " ".join([issue_descriptions[i] for i in issues if i in issue_descriptions])