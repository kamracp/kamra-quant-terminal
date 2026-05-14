def ask_ai(question):

    question = question.lower()

    if "tcs" in question and "infy" in question:

        return {
            "answer":
            "TCS is stronger in enterprise services while Infosys has better recent momentum."
        }

    elif "strongest" in question:

        return {
            "answer":
            "Current momentum appears strong in Banking and IT sectors."
        }

    elif "reliance" in question:

        return {
            "answer":
            "Reliance remains strong due to telecom and energy business expansion."
        }

    else:

        return {
            "answer":
            "AI Copilot is learning. More intelligence coming soon."
        }