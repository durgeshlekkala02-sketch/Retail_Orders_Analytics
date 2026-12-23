
import pandas as pd
import pyodbc
from sqlalchemy import create_engine, text
from urllib.parse import quote_plus

# Step 1: Read cleaned CSV file
df = pd.read_csv("data/cleaned_orders.csv")

# Convert order_date into date format
df["order_date"] = pd.to_datetime(
    df["order_date"],
    errors="coerce"
).dt.date

# Step 2: SQL Server connection details
server = "localhost"
database = "retail_analytics"
driver = "ODBC Driver 18 for SQL Server"

# Step 3: Create connection string
connection_string = (
    f"DRIVER={{{driver}}};"
    f"SERVER={server};"
    f"DATABASE={database};"
    "Trusted_Connection=yes;"
    "TrustServerCertificate=yes;"
)

connection_url = (
    "mssql+pyodbc:///?odbc_connect="
    + quote_plus(connection_string)
)

# Step 4: Connect to SQL Server
engine = create_engine(
    connection_url,
    fast_executemany=True
)

try:
    with engine.connect() as connection:
        # Check whether the table already contains data
        count = connection.execute(
            text("SELECT COUNT(*) FROM dbo.orders")
        ).scalar()

    if count > 0:
        raise Exception(
            f"The orders table already contains {count} rows. "
            "No new records were inserted to avoid duplicates."
        )

    # Step 5: Load data into SQL Server
    df.to_sql(
        name="orders",
        con=engine,
        schema="dbo",
        if_exists="append",
        index=False,
        chunksize=1000
    )

    print("Data successfully loaded into SQL Server!")
    print("Total records loaded:", len(df))

except Exception as e:
    print("Error:", e)

finally:
    engine.dispose()
