import psycopg2
import csv
import os

DB_CONFIG = {
    "dbname": "taxi_db",
    "user": "dmesg",
    "password": "Chris12",  
    "host": "localhost"
}

def connect_db():
    """Create and return database connection."""
    try:
        conn = psycopg2.connect(**DB_CONFIG)
        print("Connected to database successfully.")
        return conn
    except Exception as e:
        print("Database connection failed:", e)
        return None


def import_locations(conn, file_path):
    """Import taxi zone lookup data into locations table."""
    try:
        cursor = conn.cursor()
        with open(file_path, 'r') as f:
            reader = csv.DictReader(f)

            for row in reader:
                cursor.execute("""
                    INSERT INTO locations (locationid, borough, zone)
                    VALUES (%s, %s, %s)
                    ON CONFLICT (locationid) DO NOTHING;
                """, (
                    row["LocationID"],
                    row["Borough"],
                    row["Zone"]
                ))

        conn.commit()
        print("Locations imported successfully.")

    except Exception as e:
        print("Error importing locations:", e)


def import_trips(conn, file_path):
    """Import cleaned taxi trip data into trips table."""
    try:
        cursor = conn.cursor()
        with open(file_path, 'r') as f:
            reader = csv.DictReader(f)

            for row in reader:
                cursor.execute("""
                    INSERT INTO trips (
                        tpep_pickup_datetime,
                        tpep_dropoff_datetime,
                        pulocation_id,
                        dolocation_id,
                        fare_amount
                    )
                    VALUES (%s, %s, %s, %s, %s);
                """, (
                    row["tpep_pickup_datetime"],
                    row["tpep_dropoff_datetime"],
                    row["PULocationID"],
                    row["DOLocationID"],
                    row["fare_amount"]
                ))

        conn.commit()
        print("Trips imported successfully.")

    except Exception as e:
        print("Error importing trips:", e)


def main():
    conn = connect_db()
    if conn is None:
        return

    # 
    locations_file = "taxi_zone_lookup.csv"
    trips_file = "cleaned_taxi_data.csv"

    if os.path.exists(locations_file):
        import_locations(conn, locations_file)
    else:
        print(f"{locations_file} not found.")

    if os.path.exists(trips_file):
        import_trips(conn, trips_file)
    else:
        print(f"{trips_file} not found.")

    conn.close()
    print("Import process completed.")


if __name__ == "__main__":
    main()

