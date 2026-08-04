-- Keep a log of any SQL queries you execute as you solve the mystery.


SELECT year FROM crime_scene_reports;

SELECT month FROM crime_scene_reports;
SELECT description FROM crime_scene_reports WHERE day = 28 AND month = 7;
--10:15 am
--3 witnesses mentions courthouse
SELECT transcript FROM interviews WHERE transcript LIKE '%courthouse%';
around 3 in parking lot car, called someone (apprentice prob) and booked a flight for 29 july and withdrawing from ATM on fifer street in the morning
SELECT id FROM atm_transactions WHERE month = 7 AND day = 28 AND atm_location = 'Fifer Street';
SELECT atm_location FROM atm_transactions; 
SELECT person_id FROM bank_accounts;

SELECT account_number FROM atm_transactions WHERE id IN (SELECT id FROM atm_transactions WHERE month = 7 AND day = 28 AND year = 2020 AND atm_location = 'Fifer Street' AND transaction_type = 'withdraw');

SELECT transaction_type FROM atm_transactions;

SELECT caller FROM phone_calls WHERE year = 2020 AND month = 7 AND day = 28;

SELECT id FROM people WHERE phone_number IN (SELECT caller FROM phone_calls WHERE year = 2020 AND month = 7 AND day = 28);
SELECT person_id FROM bank_accounts WHERE account_number IN (SELECT account_number FROM atm_transactions WHERE id IN (SELECT id FROM atm_transactions WHERE month = 7 AND day = 28 AND year = 2020 AND atm_location = 'Fifer Street' AND transaction_type = 'withdraw'));

SELECT id FROM people WHERE phone_number IN (SELECT caller FROM phone_calls WHERE year = 2020 AND month = 7 AND day = 28) INTERSECT
SELECT person_id FROM bank_accounts WHERE account_number IN (SELECT account_number FROM atm_transactions WHERE id IN (SELECT id FROM atm_transactions WHERE month = 7 AND day = 28 AND year = 2020 AND atm_location = 'Fifer Street' AND transaction_type = 'withdraw'));

SELECT license_plate FROM courthouse_security_logs WHERE year = 2020 AND month = 7 AND day = 28 AND hour = 10 AND minute > 14 AND minute < 26;
SELECT id FROM people WHERE license_plate IN (SELECT license_plate FROM courthouse_security_logs WHERE year = 2020 AND month = 7 AND day = 28 AND hour = 10 AND minute > 14 AND minute < 26);
SELECT id FROM people WHERE license_plate IN (SELECT license_plate FROM courthouse_security_logs WHERE year = 2020 AND month = 7 AND day = 28 AND hour = 10 AND minute > 14 AND minute < 26) INTERSECT
SELECT id FROM people WHERE phone_number IN (SELECT caller FROM phone_calls WHERE year = 2020 AND month = 7 AND day = 28) INTERSECT
SELECT person_id FROM bank_accounts WHERE account_number IN (SELECT account_number FROM atm_transactions WHERE id IN (SELECT id FROM atm_transactions WHERE month = 7 AND day = 28 AND year = 2020 AND atm_location = 'Fifer Street' AND transaction_type = 'withdraw'));
--2 people

SELECT id FROM flights WHERE year = 2020 AND month = 7 AND day = 29
SELECT passport_number FROM passengers WHERE flight_id IN (SELECT id FROM flights WHERE year = 2020 AND month = 7 AND day = 29);
SELECT id FROM people WHERE passport_number IN (SELECT passport_number FROM passengers WHERE flight_id IN (SELECT id FROM flights WHERE year = 2020 AND month = 7 AND day = 29));

SELECT id FROM people WHERE passport_number IN (SELECT passport_number FROM passengers WHERE flight_id IN (SELECT id FROM flights WHERE year = 2020 AND month = 7 AND day = 29)) INTERSECT
SELECT id FROM people WHERE license_plate IN (SELECT license_plate FROM courthouse_security_logs WHERE year = 2020 AND month = 7 AND day = 28 AND hour = 10 AND minute > 14 AND minute < 26) INTERSECT
SELECT id FROM people WHERE phone_number IN (SELECT caller FROM phone_calls WHERE year = 2020 AND month = 7 AND day = 28) INTERSECT
SELECT person_id FROM bank_accounts WHERE account_number IN (SELECT account_number FROM atm_transactions WHERE id IN (SELECT id FROM atm_transactions WHERE month = 7 AND day = 28 AND year = 2020 AND atm_location = 'Fifer Street' AND transaction_type = 'withdraw'));

SELECT full_name FROM airports;
SELECT id FROM airports WHERE full_name = 'Fiftyville Regional Airport';
--8

SELECT id FROM people WHERE passport_number IN (SELECT passport_number FROM passengers WHERE flight_id IN (SELECT id FROM flights WHERE year = 2020 AND month = 7 AND day = 29 and origin_airport_id = 8 AND hour = 8)) INTERSECT
SELECT id FROM people WHERE license_plate IN (SELECT license_plate FROM courthouse_security_logs WHERE year = 2020 AND month = 7 AND day = 28 AND hour = 10 AND minute > 14 AND minute < 26) INTERSECT
SELECT id FROM people WHERE phone_number IN (SELECT caller FROM phone_calls WHERE year = 2020 AND month = 7 AND day = 28) INTERSECT
SELECT person_id FROM bank_accounts WHERE account_number IN (SELECT account_number FROM atm_transactions WHERE id IN (SELECT id FROM atm_transactions WHERE month = 7 AND day = 28 AND year = 2020 AND atm_location = 'Fifer Street' AND transaction_type = 'withdraw'));

--still 2

SELECT hour, minute FROM flights WHERE year = 2020 AND month = 7 AND day = 29 AND origin_airport_id = 8;
--820 is earliest

SELECT id FROM people WHERE passport_number IN (SELECT passport_number FROM passengers WHERE flight_id IN (SELECT id FROM flights WHERE year = 2020 AND month = 7 AND day = 29 and origin_airport_id = 8 AND hour = 8)) INTERSECT
SELECT id FROM people WHERE license_plate IN (SELECT license_plate FROM courthouse_security_logs WHERE year = 2020 AND month = 7 AND day = 28 AND hour = 10 AND minute > 14 AND minute < 26) INTERSECT
SELECT id FROM people WHERE phone_number IN (SELECT caller FROM phone_calls WHERE year = 2020 AND month = 7 AND day = 28) INTERSECT
SELECT person_id FROM bank_accounts WHERE account_number IN (SELECT account_number FROM atm_transactions WHERE id IN (SELECT id FROM atm_transactions WHERE month = 7 AND day = 28 AND year = 2020 AND atm_location = 'Fifer Street' AND transaction_type = 'withdraw'));

--686048
SELECT name FROM people WHERE id = 686048;
SELECT phone_number FROM people WHERE id = 686048;
SELECT receiver FROM phone_calls WHERE month = 7 AND day = 28 AND duration < 60 AND caller IN (SELECT phone_number FROM people WHERE id = 686048);
SELECT name FROM people WHERE phone_number IN (SELECT receiver FROM phone_calls WHERE month = 7 AND day = 28 AND duration < 60 AND caller IN (SELECT phone_number FROM people WHERE id = 686048));
Berthold
SELECT flight_id FROM passengers WHERE passport_number IN (SELECT passport_number FROM people WHERE id = 686048);
SELECT destination_airport_id FROM flights WHERE id IN(SELECT flight_id FROM passengers WHERE passport_number IN (SELECT passport_number FROM people WHERE id = 686048));
SELECT full_name FROM airports WHERE id IN (SELECT destination_airport_id FROM flights WHERE id IN(SELECT flight_id FROM passengers WHERE passport_number IN (SELECT passport_number FROM people WHERE id = 686048)));
