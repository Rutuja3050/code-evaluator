def generate_feedback(code, issues):
    if not issues:
        return "Excellent code! Well structured and clean."

    feedback = []
    for issue in issues:
        if issue == "Syntax Error":
            feedback.append("Fix syntax errors.")
        elif issue == "Avoid global variables":
            feedback.append("Avoid global variables.")
        elif issue == "No output statement":
            feedback.append("Add print/output for verification.")

    return " ".join(feedback)