import os

DIRECTORIO = os.path.dirname(os.path.abspath(__file__))
RUTA_BD = os.path.join(DIRECTORIO, "base_datos.db")
RUTA_SCHEMA = os.path.join(DIRECTORIO, "schema.sql")

# Diccionario que guarda el nombre del archivo como clave y la ruta al archivo como valor
ARCHIVOS_CSV = {
        "customers":os.path.join(DIRECTORIO, "data", "customers.csv"),
        "products":os.path.join(DIRECTORIO, "data", "products.csv"),
        "orders":os.path.join(DIRECTORIO, "data", "orders.csv"),
        "payments":os.path.join(DIRECTORIO, "data", "payments.csv"),
        "order_items":os.path.join(DIRECTORIO, "data", "order_items.csv"),
        "order_status_history":os.path.join(DIRECTORIO, "data", "order_status_history.csv"),
        "order_audit":os.path.join(DIRECTORIO, "data", "order_audit.csv")}
