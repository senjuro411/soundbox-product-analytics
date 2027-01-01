SELECT u.source, e.event_type, COUNT(DISTINCT e.user_id) AS users_count
FROM events e
JOIN users u ON u.user_id = e.user_id
GROUP BY u.source, e.event_type
ORDER BY u.source, users_count DESC;
