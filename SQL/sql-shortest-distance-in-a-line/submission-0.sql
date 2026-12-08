SELECT MIN(next_x - x) AS shortest
FROM (
    SELECT
        x,
        LEAD(x) OVER (ORDER BY x) AS next_x
    FROM point
) t;
