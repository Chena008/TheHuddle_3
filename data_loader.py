import sqlite3
import csv
import os

from configuracion import RUTA_BD, ARCHIVOS_CSV

# Formatea para crear el comando de insert. Para evitar SQL Injection
def crear_insert(tabla, columnas):
    nombres_columnas = ", ".join(columnas)
    signos = ", ".join(["?"] * len(columnas))

    return f"INSERT INTO {tabla} ({nombres_columnas}) VALUES ({signos})"

# Asigna valores por fila y retorna lista de valores
def preparar_valores(fila):
    valores = []

    for valor in fila.values():
        if valor == "":
            valores.append(None) # NULL en SQLite
        else:
            valores.append(valor)

    return valores


def insertar_tabla(connection, tabla, ruta_csv):

    # Para no intentar cargar si no hay conexión
    if not os.path.exists(ruta_csv):
        print(f"No existe el archivo: {ruta_csv}")
        return

    with open(ruta_csv, "r", encoding="utf-8", newline="") as archivo:
        lector = csv.DictReader(archivo)

        # Guarda una lista de columnas
        columnas = lector.fieldnames

        sql_insert = crear_insert(tabla, columnas)

        insertados = 0
        rechazados = 0

        # Por cada grupo de datos en lector
        for fila in lector:
            valores = preparar_valores(fila)

            try:
                # Intenta insertar dichos valores por cada ? (placeholder)
                connection.execute(sql_insert, valores)
                insertados += 1

            # Cuando se viola una regla de la DB.
            except sqlite3.IntegrityError as e:
                rechazados += 1

            # Cuando algo falla en el proceso de creación. Corta la tabla
            except sqlite3.OperationalError as e:
                print("Error de operación:", e)
                print(f"Se detiene la carga de {tabla}.")
                break

            # Muestra el tipo de error si no es ninguno de los de arriba
            except sqlite3.Error as e:
                rechazados += 1
                print("Error inesperado:", e)

        connection.commit()

    print(f"{tabla}: {insertados} insertados | {rechazados} rechazados")


def main():
    connection = None

    try:
        connection = sqlite3.connect(RUTA_BD)

        connection.execute("PRAGMA foreign_keys = ON;")
        connection.execute("PRAGMA journal_mode = WAL;")

        for tabla, ruta_csv in ARCHIVOS_CSV.items():
            print(f"Procesando {tabla}...")
            insertar_tabla(connection, tabla, ruta_csv)

        print("Carga terminada con éxito.")

    # Erorres al conectar, configurar o recorrer la carga
    except sqlite3.Error as e:
        print("Error:", e)

    finally:
        if connection:
            connection.close()


if __name__ == "__main__":
    main()