Input:
Two sources — a Wikipedia table (via Wayback Machine archive) listing bank names and market capitalization in USD, and a separate exchange rate CSV giving USD-to-GBP, USD-to-EUR, and USD-to-INR conversion rates.

Process:

Scrape the "By market capitalization" table from the archived URL → get Name, MC_USD_Billion.
Read the exchange rate CSV.
Multiply MC_USD_Billion by each rate to create MC_GBP_Billion, MC_EUR_Billion, MC_INR_Billion.
Load the resulting 5-column table into a CSV file (Largest_banks_data.csv) and a SQLite database table (Largest_banks inside Banks.db).
Run three queries: London office → Name + MC_GBP_Billion; Berlin office → Name + MC_EUR_Billion; New Delhi office → Name + MC_INR_Billion.
Log each stage with timestamps to code_log.txt.

Output:

Largest_banks_data.csv
Largest_banks table inside Banks.db
code_log.txt

