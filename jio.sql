SELECT COUNT(r.id) AS reading_count,
       AVG(r.value) AS avg_value,
       MAX(r.value) AS max_value
FROM devices d
LEFT JOIN readings r
  ON r.device_id = d.id
 AND r.recorded_at > start_utc
 AND r.recorded_at < end_utc
WHERE d.id = device_id
  AND d.tenant_id = auth_tenant_id
GROUP BY d.id;
