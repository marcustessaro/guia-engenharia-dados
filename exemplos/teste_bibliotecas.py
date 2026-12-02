import numpy as np
import pandas as pd
import requests
import sqlalchemy
import pyodbc

print("numpy     ", np.__version__)
print("pandas    ", pd.__version__)
print("requests  ", requests.__version__)
print("sqlalchemy", sqlalchemy.__version__)
print("pyodbc    ", pyodbc.version)
print("Drivers ODBC disponiveis:", [d for d in pyodbc.drivers() if "SQL Server" in d])

df = pd.DataFrame({
    "produto": ["A", "B", "C", "A", "B"],
    "valor": np.array([10.5, 20.0, 7.25, 3.0, 9.75]),
})
print()
print(df.groupby("produto")["valor"].sum())
