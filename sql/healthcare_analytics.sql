
-- ============================================
-- HEALTHCARE DATA INTEGRATION PLATFORM
-- SQL ANALYTICS
-- ============================================


-- 1. Total number of patients
SELECT
    COUNT(*) AS total_patients
FROM patients;


-- 2. Patient distribution by city
SELECT
    city,
    COUNT(*) AS total_patients
FROM patients
GROUP BY city
ORDER BY total_patients DESC;


-- 3. Patient age group analysis
SELECT
    CASE
        WHEN age <= 18 THEN '0-18'
        WHEN age <= 35 THEN '19-35'
        WHEN age <= 50 THEN '36-50'
        WHEN age <= 65 THEN '51-65'
        ELSE 'Above 65'
    END AS age_group,
    COUNT(*) AS patient_count
FROM patients
GROUP BY
    CASE
        WHEN age <= 18 THEN '0-18'
        WHEN age <= 35 THEN '19-35'
        WHEN age <= 50 THEN '36-50'
        WHEN age <= 65 THEN '51-65'
        ELSE 'Above 65'
    END
ORDER BY patient_count DESC;


-- 4. Total appointments by department
SELECT
    department,
    COUNT(*) AS total_appointments
FROM appointments
GROUP BY department
ORDER BY total_appointments DESC;


-- 5. Appointment status analysis
SELECT
    status,
    COUNT(*) AS total_appointments
FROM appointments
GROUP BY status
ORDER BY total_appointments DESC;


-- 6. Monthly appointment trends
SELECT
    DATE_FORMAT(appointment_date, '%Y-%m') AS appointment_month,
    COUNT(*) AS total_appointments
FROM appointments
GROUP BY DATE_FORMAT(appointment_date, '%Y-%m')
ORDER BY appointment_month;


-- 7. Total billing amount by payment status
SELECT
    payment_status,
    COUNT(*) AS total_bills,
    SUM(amount) AS total_billed_amount
FROM billing
GROUP BY payment_status
ORDER BY total_billed_amount DESC;


-- 8. Total paid amount
SELECT
    SUM(amount) AS total_paid_amount
FROM billing
WHERE payment_status = 'Paid';


-- 9. Pending payment amount
SELECT
    SUM(amount) AS total_pending_amount
FROM billing
WHERE payment_status = 'Pending';


-- 10. Department-wise appointment completion
SELECT
    department,
    COUNT(*) AS total_appointments,
    SUM(CASE WHEN status = 'Completed' THEN 1 ELSE 0 END)
        AS completed_appointments
FROM appointments
GROUP BY department
ORDER BY completed_appointments DESC;
