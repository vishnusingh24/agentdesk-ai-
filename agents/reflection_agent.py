def should_retry(result):
    if not result:
        return True

    result_text = str(result).lower()

    failure_signals = [
        "error",
        "no results",
        "couldn't understand",
        "unknown agent",
        "no csv file loaded",
        "no pdf uploaded",
        "failed",
        "empty"
    ]

    for signal in failure_signals:
        if signal in result_text:
            return True

    return False


def improve_query(agent, original_query):
    query = original_query.lower()

    if agent == "web":
        if "latest" not in query:
            return f"latest {original_query}"

        return f"{original_query} current news"

    elif agent == "csv":
        replacements = {
            "strongest geography": "top country by sales",
            "best region": "top territory by sales",
            "best customer": "top customer by sales"
        }

        for vague, better in replacements.items():
            if vague in query:
                return better

        return original_query

    elif agent == "llm":
        return f"Answer more clearly with available memory context: {original_query}"

    return original_query