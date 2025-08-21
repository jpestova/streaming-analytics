-- DAU/MAU (ClickHouse flavor)
WITH daily AS (
  SELECT toDate(timestamp) AS dt, uniqExact(user_id) AS dau
  FROM events
  GROUP BY dt
),
monthly AS (
  SELECT toStartOfMonth(timestamp) AS m, uniqExact(user_id) AS mau
  FROM events
  GROUP BY m
)
SELECT d.dt, d.dau, m.mau, d.dau / m.mau AS dau_mau_ratio
FROM daily d
JOIN monthly m ON toStartOfMonth(d.dt) = m.m
ORDER BY d.dt;

-- Skip / Complete rates by genre
SELECT
  genre,
  sum(event = 'skip') AS skips,
  sum(event = 'play_complete') AS completes,
  completes / NULLIF(skips + completes, 0) AS completion_rate
FROM events
GROUP BY genre
ORDER BY completion_rate DESC;

-- Cohort retention by first seen week (sketch)
WITH first_seen AS (
  SELECT user_id, toStartOfWeek(toDate(min(timestamp))) AS cohort
  FROM events
  GROUP BY user_id
),
activity AS (
  SELECT e.user_id, toStartOfWeek(toDate(e.timestamp)) AS wk
  FROM events e
  GROUP BY e.user_id, toStartOfWeek(toDate(e.timestamp))
)
SELECT cohort, wk, countDistinct(activity.user_id) AS active_users
FROM activity
JOIN first_seen USING (user_id)
ORDER BY cohort, wk;

-- A/B completion by group
WITH per_user AS (
  SELECT user_id, any(ab_group) AS ab_group,
         countIf(event='play_start') AS starts,
         countIf(event='play_complete') AS completes
  FROM events
  GROUP BY user_id
)
SELECT ab_group,
       sum(completes) AS total_completes,
       sum(starts) AS total_starts,
       total_completes / NULLIF(total_starts,0) AS completion_rate
FROM per_user
GROUP BY ab_group;