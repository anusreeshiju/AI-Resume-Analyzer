def calculate_ats_score(data):

    score = 0
    suggestions = []


    skills = data.get("skills", [])


    if len(skills) >= 5:
        score += 40
    else:
        suggestions.append(
            "Add more technical skills."
        )


    if data.get("email"):
        score += 10


    if data.get("phone"):
        score += 10


    if data.get("projects"):
        score += 20
    else:
        suggestions.append(
            "Add projects with descriptions."
        )


    if "linkedin" in data.get(
        "text",
        ""
    ).lower():

        score += 10

    else:
        suggestions.append(
            "Add your LinkedIn profile."
        )


    if "github" in data.get(
        "text",
        ""
    ).lower():

        score += 10

    else:
        suggestions.append(
            "Add your GitHub profile."
        )


    return score, suggestions