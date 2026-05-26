import pandas as pd
import re


def load_csv(uploaded_file):
    try:
        if uploaded_file.name.endswith(".csv"):
            try:
                df = pd.read_csv(uploaded_file)
            except:
                uploaded_file.seek(0)
                df = pd.read_csv(uploaded_file, encoding="latin1")
        else:
            df = pd.read_excel(uploaded_file)

        return df

    except Exception as e:
        print("CSV LOAD ERROR:", e)
        return None


def detect_metric(question):
    q = question.lower()

    if "average" in q or "avg" in q:
        return "mean"

    if "count" in q:
        return "count"

    return "sum"


def detect_group_column(question, df):
    q = question.lower()

    mapping = {
        "customer": "CUSTOMERNAME",
        "country": "COUNTRY",
        "city": "CITY",
        "state": "STATE",
        "territory": "TERRITORY",
        "product": "PRODUCTLINE",
        "month": "MONTH_ID",
        "quarter": "QTR_ID",
        "year": "YEAR_ID"
    }

    for keyword, column in mapping.items():
        if keyword in q and column in df.columns:
            return column

    return None


def detect_limit(question):
    match = re.search(r'\b(\d+)\b', question)
    if match:
        return int(match.group(1))
    return 10


def query_csv(df, question):
    try:
        if df is None:
            return {
                "type": "text",
                "content": "No CSV loaded."
            }

        q = question.lower()

        # Basic metadata
        if "row" in q:
            return {
                "type": "text",
                "content": f"Total rows: {len(df)}"
            }

        if "column" in q:
            return {
                "type": "text",
                "content": f"Columns: {', '.join(df.columns)}"
            }

        # Total revenue
        if "total sales" in q or "total revenue" in q:
            total = df["SALES"].sum()
            return {
                "type": "text",
                "content": f"Total Sales Revenue: ${total:,.2f}"
            }

        # Dynamic analytics
        group_col = detect_group_column(q, df)
        metric = detect_metric(q)
        limit = detect_limit(q)

        if group_col and "SALES" in df.columns:
            grouped = df.groupby(group_col)["SALES"]

            if metric == "mean":
                result = grouped.mean()

            elif metric == "count":
                result = grouped.count()

            else:
                result = grouped.sum()

            # Top
            if "top" in q or "highest" in q:
                result = result.sort_values(ascending=False).head(limit)

            # Bottom
            elif "bottom" in q or "lowest" in q:
                result = result.sort_values(ascending=True).head(limit)

            else:
                result = result.sort_values(ascending=False)

            if any(word in q for word in ["chart", "graph", "plot"]):
                return {
                    "type": "chart",
                    "title": f"{metric.title()} Sales by {group_col}",
                    "data": result
                }

            return {
                "type": "text",
                "content": result.to_string()
            }

        return {
            "type": "text",
            "content": "Sorry, I couldn't understand that analytics query."
        }

    except Exception as e:
        return {
            "type": "text",
            "content": f"CSV query failed: {str(e)}"
        }