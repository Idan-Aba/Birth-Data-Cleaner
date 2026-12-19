import csv

print("=== Birth Registration Data Cleaner ===")

# 1. Read the raw CSPro export
with open('birth_data.csv', 'r') as file:
    reader = csv.DictReader(file)
    rows = list(reader)
    print(f"Raw rows: {len(rows)}")

cleaned = []
seen_ids = set()

for row in rows:
    # 2. Remove empty rows
    if not row['child_name'].strip():
        continue

    # 3. Remove duplicates using birth ID
    birth_id = row['birth_id'].strip()
    if birth_id in seen_ids:
        print(f"Duplicate removed: {birth_id}")
        continue
    seen_ids.add(birth_id)

    # 4. Clean name - Capitalize well
    row['child_name'] = row['child_name'].strip().title()

    # 5. Fix SEX - make am M or F only
    sex = row['sex'].strip().upper()
    if sex in ['1', 'MALE', 'M']:
        row['sex'] = 'M'
    elif sex in ['2', 'FEMALE', 'F']:
        row['sex'] = 'F'
    else:
        row['sex'] = 'Unknown'

    # 6. Fix Date - change 20240105 to 2024-01-05
    dob = row['dob'].strip()
    if len(dob) == 8:
        row['dob'] = f"{dob[0:4]}-{dob[4:6]}-{dob[6:8]}"

    cleaned.append(row)

# 7. Save cleaned data
with open('birth_data_cleaned.csv', 'w', newline='') as file:
    writer = csv.DictWriter(file, fieldnames=cleaned[0].keys())
    writer.writeheader()
    writer.writerows(cleaned)

print(f"Cleaned rows: {len(cleaned)}")
print("Done! Check birth_data_cleaned.csv")