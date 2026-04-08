from langchain_community.llms import Ollama
from backend.prompts import REWRITE_PROMPT, EXPLANATION_PROMPT
from backend.tone_classifier import rule_based_classify, format_issues_for_prompt
from backend.validator import validate_and_clean
# llm = Ollama(model="llama3")
llm = Ollama(model="llama3.2", num_predict=300, temperature=0.5)


# import os
# from langchain_huggingface import HuggingFaceEndpoint
# from backend.prompts import REWRITE_PROMPT, EXPLANATION_PROMPT
# from backend.tone_classifier import rule_based_classify, format_issues_for_prompt
# from backend.validator import validate_and_clean


# llm = HuggingFaceEndpoint(
#     repo_id="mistralai/Mistral-7B-Instruct-v0.3",
#     huggingfacehub_api_token=HF_TOKEN,
#     temperature=0.6,
#     max_new_tokens=512
# )

RECIPIENT_TONE = {
    "Professor": "Use formal academic language. Be respectful and deferential. Avoid casual phrasing.",
    "Manager": "Use professional corporate tone. Be concise, confident and solution-oriented.",
    "Colleague": "Use a friendly but professional tone. Keep it warm and collaborative.",
    "Client": "Use polished business language. Be courteous, clear and service-oriented."
}

URGENCY_TONE = {
    "Normal": "Use a calm, measured tone with no time pressure implied.",
    "Urgent": "Politely convey urgency. Use phrases like 'at your earliest convenience' or 'as soon as possible'."
}


def explain_rewrite(original_email, rewritten_email, recipient, urgency):

    prompt = EXPLANATION_PROMPT.format(
        recipient=recipient,
        urgency=urgency,
        original_email=original_email,
        rewritten_email=rewritten_email
    )

    response = llm.invoke(prompt)
    return response


def rewrite_email(email_text, recipient, urgency, language="English"):

    cleaned_text, status = validate_and_clean(email_text)

    if status == "too_short":
        return "too_short"

    if status == "already_professional":
        return "already_professional"

    recipient_instruction = RECIPIENT_TONE.get(recipient, "Use professional language.")
    urgency_instruction = URGENCY_TONE.get(urgency, "Use a calm tone.")

    issues = rule_based_classify(cleaned_text)
    tone_issues = format_issues_for_prompt(issues)

    prompt = REWRITE_PROMPT.format(
        recipient=recipient,
        urgency=urgency,
        language=language,
        tone_issues=tone_issues,
        recipient_instruction=recipient_instruction,
        urgency_instruction=urgency_instruction,
        email_text=cleaned_text
    )

    response = llm.invoke(prompt)
    return response


# def rewrite_email(email_text, recipient, urgency):
#     try:
#         cleaned_text, status = validate_and_clean(email_text)

#         if status == "too_short":
#             return "too_short"

#         if status == "already_professional":
#             return "already_professional"

#         recipient_instruction = RECIPIENT_TONE.get(recipient, "Use professional language.")
#         urgency_instruction = URGENCY_TONE.get(urgency, "Use a calm tone.")

#         issues = rule_based_classify(cleaned_text)
#         tone_issues = format_issues_for_prompt(issues)

#         prompt = REWRITE_PROMPT.format(
#             recipient=recipient,
#             urgency=urgency,
#             tone_issues=tone_issues,
#             recipient_instruction=recipient_instruction,
#             urgency_instruction=urgency_instruction,
#             email_text=cleaned_text
#         )

#         response = llm.invoke(prompt)
#         return response

#     except Exception as e:
#         return f"error::{str(e)}"


def explain_rewrite(original_email, rewritten_email, recipient, urgency):
    try:
        prompt = EXPLANATION_PROMPT.format(
            recipient=recipient,
            urgency=urgency,
            original_email=original_email,
            rewritten_email=rewritten_email
        )
        response = llm.invoke(prompt)
        return response

    except Exception as e:
        return f"error::{str(e)}"


if __name__ == "__main__":

    email = input("Enter email: ")

    output = rewrite_email(email, "Colleague", "Normal")

    print("\nRewritten Email:\n")
    print(output)