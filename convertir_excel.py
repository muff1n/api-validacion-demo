import pandas as pd
import sqlite3

# 1. Leer el Excel
df = pd.read_excel("datos.xlsx")

print("Columnas detectadas:", df.columns)

# 2. Crear base de datos SQLite
conn = sqlite3.connect("datos.db")

# 3. Exportar a la BD
df.to_sql("registros", conn, if_exists="replace", index=False)

conn.close()

print("Base de datos creada correctamente (datos.db)")
