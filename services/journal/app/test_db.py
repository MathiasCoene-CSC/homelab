
from db import get_db_connection

try:
    with get_db_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT version();")
            version = cur.fetchone()
            print("Databaseverbinding geslaagd!")
            print(version[0])

except Exception as error:
    print("Databaseverbinding mislukt:")
    print(error)
