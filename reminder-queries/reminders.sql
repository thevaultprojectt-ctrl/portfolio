-- Appointments in the next 24 hours that have not had a reminder.
SELECT id, client, starts_at
FROM appointments
WHERE reminded_at IS NULL
  AND starts_at > :now
  AND starts_at <= datetime(:now, '+24 hours')
ORDER BY starts_at;
