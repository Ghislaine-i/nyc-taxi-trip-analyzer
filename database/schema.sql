CREATE TABLE locations (
    location_id INTEGER PRIMARY KEY,
    borough VARCHAR(50),
    zone VARCHAR(100),
    service_zone VARCHAR(50)
);

CREATE TABLE trips (
    trip_id SERIAL PRIMARY KEY,
    vendor_id INTEGER,
    tpep_pickup_datetime TIMESTAMP,
    tpep_dropoff_datetime TIMESTAMP,
    passenger_count INTEGER,
    trip_distance DECIMAL(10,2),
    pulocation_id INTEGER REFERENCES locations(location_id),
    dolocation_id INTEGER REFERENCES locations(location_id),
    fare_amount DECIMAL(10,2),
    tip_amount DECIMAL(10,2),
    tolls_amount DECIMAL(10,2),
    total_amount DECIMAL(10,2),
    trip_duration_minutes DECIMAL(10,2),
    avg_speed_mph DECIMAL(10,2),
    fare_per_mile DECIMAL(10,2)
);

