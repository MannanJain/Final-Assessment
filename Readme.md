📊 Springer Capital – Referral Program Data Pipeline
📌 Project Overview

This project builds a data profiling and processing pipeline to analyze a referral program and detect potential fraud.
The pipeline loads referral datasets, cleans and processes data, applies business rules, and generates a final report identifying valid and invalid referral rewards.

The project is containerized using Docker to ensure reproducibility and easy deployment.

🎯 Objectives

Profile referral datasets (null counts, distinct counts)

Clean and standardize raw data

Merge multiple business tables

Implement fraud detection business logic

Generate a validated referral rewards report

Provide documentation for technical and business users

📂 Dataset Tables Used

user_referrals

user_referral_logs

user_logs

user_referral_statuses

referral_rewards

paid_transactions

lead_logs

⚙️ Tools & Technologies
Tool	Purpose
Python	Data processing
Pandas	Data profiling & transformation
Docker	Containerization
GitHub	Version control
CSV/XLSX	Data storage
🧹 Data Processing Steps
1️⃣ Data Loading

Import CSV/XLSX files into Pandas DataFrames.

2️⃣ Data Cleaning

Handle missing values

Correct data types

Remove duplicates

3️⃣ Data Transformation

Timezone conversion from UTC

Table joins across datasets

String standardization

Referral source categorization

4️⃣ Fraud Detection Logic

Valid reward criteria include:

Successful referral status

Paid transaction exists

Reward value > 0

Transaction timing validity

Membership active

Reward granted

Invalid cases are flagged automatically.

📈 Output

Final report:

final_referral_report.csv


Contains:

Referral details

Transaction info

Reward data

Fraud validation flag

🐳 Running With Docker
Build image:
docker build -t referral-project .

Run container:
docker run referral-project


(If exporting files outside container:)

docker run -v %cd%:/app referral-project

📊 Data Profiling

Profiling includes:

Null value counts

Distinct value counts

Column data types

Output:

data_profiling_report.csv

📖 Documentation Included

Data dictionary (Excel)

Script documentation

Docker setup guide

🚀 Future Improvements

Automated scheduling (Airflow)

Dashboard visualization

Advanced fraud detection ML model