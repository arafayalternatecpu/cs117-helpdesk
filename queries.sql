-- CS-117 Help Desk: three questions lab staff might ask.
-- Run in DB Browser for SQLite (Execute SQL tab) on devices.db.

-- Q1: Which devices need repair, and who or where are they assigned to?
SELECT device_id, device_type, assigned_to
FROM devices
WHERE status = 'Repair';

-- Q2: How many devices of each type do we have?
SELECT device_type, COUNT(*) AS total
FROM devices
GROUP BY device_type
ORDER BY total DESC, device_type;

-- Q3: Which active devices are in use, listed by person or place?
SELECT assigned_to, device_id, device_type
FROM devices
WHERE status = 'Active'
ORDER BY assigned_to;
