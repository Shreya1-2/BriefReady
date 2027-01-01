def generate_project_brief(original_request, analysis):

    confirmed = analysis.get("confirmed", [])
    unclear = analysis.get("unclear", [])
    missing = analysis.get("missing", [])

    brief = f"""
BRIEFREADY – PROJECT REQUIREMENT BRIEF
=====================================

PROJECT OVERVIEW
----------------
Original Client Request:
{original_request}

CONFIRMED REQUIREMENTS
---------------------
"""

    for index, item in enumerate(confirmed, 1):
        brief += (
            f"\n{index}. {item.get('requirement', '')}\n"
            f"   Evidence: {item.get('evidence', '')}\n"
        )

    if not confirmed:
        brief += "\nNo confirmed requirements identified.\n"

    brief += "\nUNCLEAR REQUIREMENTS\n--------------------\n"

    for index, item in enumerate(unclear, 1):
        brief += (
            f"\n{index}. {item.get('requirement', '')}\n"
            f"   Evidence: {item.get('evidence', '')}\n"
            f"   Clarification: {item.get('question', '')}\n"
        )

    if not unclear:
        brief += "\nNo unclear requirements identified.\n"

    brief += "\nMISSING INFORMATION\n-------------------\n"

    for index, item in enumerate(missing, 1):
        brief += (
            f"\n{index}. {item.get('requirement', '')}\n"
            f"   Status: To be confirmed\n"
            f"   Client Question: {item.get('question', '')}\n"
        )

    if not missing:
        brief += "\nNo missing information identified.\n"

    brief += """

PROJECT STATUS
--------------
Requirements analysis completed.
Unclear and missing items require client confirmation.

-------------------------------------
BriefReady by ClarityForge
Evidence before assumptions.
"""

    return brief


def generate_deliverables(analysis):

    confirmed = analysis.get("confirmed", [])
    unclear = analysis.get("unclear", [])
    missing = analysis.get("missing", [])

    deliverables = []

    # Only confirmed requirements become confirmed deliverables.
    for item in confirmed:
        deliverables.append(
            {"name": item.get("requirement", ""), "status": "Confirmed"}
        )

    # Unclear requirements need clarification.
    for item in unclear:
        deliverables.append(
            {"name": item.get("requirement", ""), "status": "Needs clarification"}
        )

    # Missing items remain pending confirmation.
    for item in missing:
        deliverables.append(
            {"name": item.get("requirement", ""), "status": "Pending confirmation"}
        )

    return deliverables


def generate_deliverables(analysis):

    confirmed = analysis.get("confirmed", [])
    unclear = analysis.get("unclear", [])
    missing = analysis.get("missing", [])

    deliverables = []

    for item in confirmed:
        deliverables.append(
            {"name": item.get("requirement", ""), "status": "Confirmed"}
        )

    for item in unclear:
        deliverables.append(
            {"name": item.get("requirement", ""), "status": "Needs clarification"}
        )

    for item in missing:
        deliverables.append(
            {"name": item.get("requirement", ""), "status": "Pending confirmation"}
        )

    return deliverables


def generate_prioritised_questions(analysis):

    unclear = analysis.get("unclear", [])
    missing = analysis.get("missing", [])

    questions = []

    high_priority_keywords = [
        "payment",
        "authentication",
        "login",
        "purchase",
        "checkout",
        "security",
        "order",
    ]

    for item in unclear:
        requirement = item.get("requirement", "")
        question = item.get("question", "")

        text = (requirement + " " + question).lower()

        priority = (
            "High" if any(word in text for word in high_priority_keywords) else "Medium"
        )

        questions.append(
            {"requirement": requirement, "question": question, "priority": priority}
        )

    for item in missing:
        requirement = item.get("requirement", "")
        question = item.get("question", "")

        text = (requirement + " " + question).lower()

        priority = (
            "High" if any(word in text for word in high_priority_keywords) else "Medium"
        )

        questions.append(
            {"requirement": requirement, "question": question, "priority": priority}
        )

    priority_order = {"High": 1, "Medium": 2}

    questions.sort(key=lambda item: priority_order[item["priority"]])

    return questions
