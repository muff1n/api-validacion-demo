from fastapi import FastAPI
import sqlite3

app = FastAPI(title="API Validación Demo")

DB_NAME = "datos.db"

@app.get("/validar/{placa}")
def validar_placa(placa: str):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute(
        "SELECT PLACA, ESTADO FROM registros WHERE PLACA = ?",
        (placa.upper(),)
    )

    row = cursor.fetchone()
    conn.close()

    if row:
        return {
            "existe": True,
            "placa": row[0],
            "estado": row[1]
        }
    else:
        return {
            "existe": False
        }