def calculator_tool(query):
    try:
        expression = (
            query.lower()
            .replace("calculate", "")
            .replace("what is", "")
            .strip()
        )

        result = eval(expression)

        return f"Result: {result}"

    except Exception:
        return "Could not calculate that."