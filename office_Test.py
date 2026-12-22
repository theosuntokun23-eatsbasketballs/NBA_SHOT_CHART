import pandas as pd
sheet_id = "1hQzFJ3YGf0zJzJ47LRo6RCA2Dy4ImKavNvyBYzQrZWw"
sheet_name = "Test"
url = f"https://docs.google.com/spreadsheets/d/{sheet_id}/gviz/tq?tqx=out:csv&sheet={sheet_name}"
df = pd.read_csv(url)
col = df["appt time"]
# print(col.head())
print("helo blah balha blah you have appt at "+ df["appt time"].iloc[0])