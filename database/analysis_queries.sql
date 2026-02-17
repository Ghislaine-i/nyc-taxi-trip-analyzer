
SELECT COUNT(*) FROM trips;

SELECT AVG(fare_amount) FROM trips;

SELECT EXTRACT(HOUR FROM tpep_pickup_datetime) AS hour,
       COUNT(*) AS total_trips
FROM trips
GROUP BY hour
ORDER BY total_trips DESC;

