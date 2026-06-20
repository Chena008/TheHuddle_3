import sqlite3

from configuracion import (
    RUTA_BD,
    RUTA_SCHEMA,
)

def main():
    connection = None

    try:
        connection = sqlite3.connect(RUTA_BD)

        connection.execute("PRAGMA foreign_keys = ON;")
        connection.execute("PRAGMA journal_mode = WAL;")

        with open(RUTA_SCHEMA, "r", encoding="utf-8") as archivo:
            sql = archivo.read()

        connection.executescript(sql)
        connection.commit()

        print("Base creada correctamente.")

    except sqlite3.Error as e:
        if connection:
            connection.rollback()

        print("Error:",e)

    finally:
        if connection:
            connection.close()


if __name__=="__main__":
    main()