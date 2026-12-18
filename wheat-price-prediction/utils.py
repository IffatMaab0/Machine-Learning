import pandas as pd

def load_data():
    """
    Loads the cleaned wheat dataset and returns it.
    """

    data = pd.read_csv("YearMonthWiseReport_Cleaned.csv")

    data["Date"] = pd.to_datetime(data["Date"])

    data = data.sort_values(by="Date")

    return data