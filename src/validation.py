import pandas as pd

# Read CSV
df = pd.read_csv("data/raw/customers.csv")

print("\n ORIGINAL DATA")
print(df)

# -----------------------------
# NULL VALUE CHECK
# -----------------------------

print("\n NULL VALUES")
print(df.isnull().sum())

# -----------------------------
# DUPLICATE CHECK
# -----------------------------

duplicates = df[df.duplicated()]

print("\n DUPLICATE ROWS")
print(duplicates)

# -----------------------------
# INVALID EMAIL CHECK
# -----------------------------

invalid_emails = df[~df["email"].str.contains("@", na=False)]

print("\n INVALID EMAILS")
print(invalid_emails)