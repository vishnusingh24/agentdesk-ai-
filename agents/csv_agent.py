from tools.csv_tool import query_csv


def run_csv_agent(query, csv_df):
    if csv_df is None:
        return {
            "type": "text",
            "content": "No CSV file loaded."
        }

    result = query_csv(csv_df, query)

    return result