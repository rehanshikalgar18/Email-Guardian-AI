import pandas as pd
import os
from datetime import datetime


FILE = "history/scan_history.csv"


def save_history(prediction, risk_score, urls, keywords):

    row = {
        "Date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "Prediction": "Spam" if prediction == 1 else "Safe",
        "RiskScore": risk_score,
        "URLs": len(urls),
        "Keywords": len(keywords)
    }

    if os.path.exists(FILE):

        df = pd.read_csv(FILE)

    else:

        df = pd.DataFrame(columns=[
            "Date",
            "Prediction",
            "RiskScore",
            "URLs",
            "Keywords"
        ])

    df.loc[len(df)] = row

    df.to_csv(FILE, index=False)


def load_history():

    return pd.read_csv(FILE)