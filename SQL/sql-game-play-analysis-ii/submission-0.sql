SELECT
    a.player_id,
    a.device_id
FROM activity a
JOIN (
    SELECT
        player_id,
        MIN(event_date) AS first_login
    FROM activity
    GROUP BY player_id
) t
ON a.player_id = t.player_id
AND a.event_date = t.first_login;

