import csv
import boto3
from datetime import datetime

# Configuration 
CSV_FILE = 'sample_data.csv'  # Path to CSV file
BUCKET_NAME = 'richard-gmp-lab-data-2026-288761751985-eu-west-2-an' 
S3_KEY = 'uploads/validated_data.csv'  # S3 key for the uploaded file

# Lists to store results
valid_rows = []
invalid_rows = []

# Read and validate the CSV 
with open(CSV_FILE, newline='') as file:
    reader = csv.DictReader(file)
    for row in reader:
        # Check 1 - no empty fields 
        if not all(row.values()):
            row ['reason'] = 'Missing value'
            invalid_rows.append(row)
            continue
        # Check 2 - result must be a number
        try:
            float(row['result'])
            valid_rows.append(row)
        except ValueError:
            row['reason'] = 'Result is not a number'
            invalid_rows.append(row)    
# Print Summary
print(f"Total rows processed: {len(valid_rows) + len(invalid_rows)}")
print(f"Valid rows: {len(valid_rows)}")
print(f"Invalid rows: {len(invalid_rows)}")
if invalid_rows:
    print("\nInvalid rows:")
    for row in invalid_rows:
        print(f" {row['sample_id']} - {row['reason']}")

# Upload valid rows to S3
if valid_rows:
    s3 = boto3.client('s3', region_name='eu-west-2')
    with open('validated_data.csv', 'w', newline='') as outfile:
        writer = csv.DictWriter(outfile, fieldnames=['sample_id', 'test_name', 'result', 'unit', 'timestamp'])
        writer.writeheader()
        writer.writerows(valid_rows)
    s3.upload_file('validated_data.csv', BUCKET_NAME, S3_KEY)
    print(f"\nUploaded {len(valid_rows)} valid rows to S3")
    print(f"Location: s3://{BUCKET_NAME}/{S3_KEY}")
else:
    print("No valid rows to upload")
    


        
    