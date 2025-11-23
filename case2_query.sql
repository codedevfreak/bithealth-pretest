-- case2_query.sql
-- Tujuan:
-- Mendapatkan Top 5 most recent visits ke departemen Neurology
-- Dengan syarat:
-- 1. Usia pasien > 50
-- 2. Jumlah symptom pada visit tersebut >= 3
-- 3. Urut dari tanggal paling baru

SELECT
    p.name AS patient_name,
    p.age AS patient_age,
    v.visit_date AS visit_date,
    COUNT(s.id) AS symptom_count
FROM visits v
JOIN patients p ON p.id = v.patient_id
JOIN symptoms s ON s.visit_id = v.id
WHERE v.department = 'Neurology'
  AND p.age > 50
GROUP BY v.id, p.name, p.age, v.visit_date
HAVING COUNT(s.id) >= 3
ORDER BY v.visit_date DESC
LIMIT 5;
