
import pandas as pd


def investigate_collection_bug():

    file_path = "data/collections.csv"

    try:
        data = pd.read_csv(file_path)

        total_records = len(data)

        completed = data[data["status"] == "Completed"]
        pending = data[data["status"] == "Pending"]

        completed_count = len(completed)
        pending_count = len(pending)

        completed_amount = completed["amount"].sum()
        total_amount = data["amount"].sum()

        result = {
            "total_records": total_records,
            "completed_count": completed_count,
            "pending_count": pending_count,
            "completed_amount": completed_amount,
            "total_amount": total_amount
        }

        return result

    except Exception as e:
        return {"error": str(e)}
