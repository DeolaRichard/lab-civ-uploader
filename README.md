# Lab CSV Validator and S3 Uploader

A Python script that validates lab sample data from a CSV file 
and uploads clean records to AWS S3.

## What It Does
- Reads lab sample data from a CSV file
- Validates each row for missing values and non-numeric results
- Flags invalid rows with reasons
- Uploads only valid data to an AWS S3 bucket using Boto3

## Technologies Used
- Python 3.9
- AWS S3
- Boto3 (AWS SDK for Python)

## Background
Built as part of an AWS cloud engineering learning journey, 
combining GMP lab data management experience with cloud automation.
