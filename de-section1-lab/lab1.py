from pathlib import Path
import pandas as pd
import numpy as np

BRONZE = Path("path/bronze")
SILVER = Path("path/silver")
GOLD = Path("path/gold")

for p in [BRONZE, SILVER, GOLD]:
    p.mkdir(parents=True,exist_ok=True)

    RAW_URL = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/tips.csv"

    def exctract_to_to_bronze():
        df = pd.read_csv(RAW_URL)
        out_path = BRONZE / "tips_raw.csv"
        df.to_csv(out_path, index=False)
        print(f"[BRONZE] wrote {out_path} with {len(df)} rows")
        return out_path
    
    if __name__ =="__main__":
        exctract_to_bronze()