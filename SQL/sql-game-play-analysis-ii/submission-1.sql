SELECT DISTINCT ON (player_id)
    player_id,
    device_id
FROM activity
ORDER BY player_id, event_date ASC;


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

