# Birth Registration Data Cleaner

Python app that cleans CSPro birth registration data exported as CSV.

## What it fixes
- Removes duplicate Birth IDs
- Removes empty rows (no child name)
- Fixes names: amara okonkwo -> Amara Okonkwo
- Fixes SEX: 1 / MALE / M -> M, 2 / FEMALE / F -> F
- Fixes Date: 20240105 -> 2024-01-05

## How to run (without Docker)