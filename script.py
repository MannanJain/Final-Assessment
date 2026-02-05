import pandas as pd
import os

print("Starting referral pipeline...")

# -------------------------------------------------
# 1. FILE PATH SETUP (VERY IMPORTANT)
# -------------------------------------------------
DATA_PATH = r"C:\Users\garvj\OneDrive\Documents\Test Data"

def load_csv(filename):
    path = os.path.join(DATA_PATH, filename)

    if not os.path.exists(path):
        print(f"⚠ File missing: {filename}")
        return pd.DataFrame()

    df = pd.read_csv(path)
    df.columns = df.columns.str.strip()
    print(f"Loaded {filename} shape:", df.shape)
    return df


# -------------------------------------------------
# 2. LOAD ALL TABLES
# -------------------------------------------------
user_referrals = load_csv("user_referrals.csv")
referral_logs = load_csv("user_referral_logs.csv")
user_logs = load_csv("user_logs.csv")
referral_statuses = load_csv("user_referral_statuses.csv")
referral_rewards = load_csv("referral_rewards.csv")
transactions = load_csv("paid_transactions.csv")
leads = load_csv("lead_logs.csv")


# -------------------------------------------------
# 3. BASIC DATA CLEANING
# -------------------------------------------------
for df in [
    user_referrals, referral_logs, user_logs,
    referral_statuses, referral_rewards,
    transactions, leads
]:
    if not df.empty:
        df.columns = df.columns.str.strip()


# -------------------------------------------------
# 4. JOIN TABLES STEP BY STEP
# -------------------------------------------------
merged = user_referrals.copy()

print("\nJoining tables...")

# Referral logs join
if not referral_logs.empty and "referral_id" in merged.columns:
    merged = merged.merge(
        referral_logs,
        left_on="referral_id",
        right_on="user_referral_id",
        how="left"
    )


# Referral status join
if not referral_statuses.empty and "user_referral_status_id" in merged.columns:
    merged = merged.merge(
        referral_statuses,
        left_on="user_referral_status_id",
        right_on="id",
        how="left"
    )


# Reward join
if not referral_rewards.empty and "referral_reward_id" in merged.columns:
    merged = merged.merge(
        referral_rewards,
        left_on="referral_reward_id",
        right_on="id",
        how="left"
    )


# Transactions join
if not transactions.empty and "transaction_id" in merged.columns:
    merged = merged.merge(
        transactions,
        on="transaction_id",
        how="left"
    )


# Lead join (FIXED YOUR ERROR HERE)
if not leads.empty:
    if "referee_id" in merged.columns and "lead_id" in leads.columns:
        merged = merged.merge(
            leads,
            left_on="referee_id",
            right_on="lead_id",
            how="left"
        )


# User info join (referrer details)
if not user_logs.empty and "referrer_id" in merged.columns:
    merged = merged.merge(
        user_logs,
        left_on="referrer_id",
        right_on="user_id",
        how="left",
        suffixes=("", "_referrer")
    )


print("Final merged shape:", merged.shape)


# -------------------------------------------------
# 5. SIMPLE DATA PROFILING
# -------------------------------------------------
print("\nData profiling:")
print(merged.describe(include="all"))
print("\nMissing values:")
print(merged.isnull().sum())


# -------------------------------------------------
# 6. FRAUD DETECTION RULES (EXAMPLE)
# -------------------------------------------------
print("\nRunning fraud checks...")

fraud_flags = []

if "referrer_id" in merged.columns:
    duplicate_referrals = (
        merged.groupby("referrer_id")
        .size()
        .reset_index(name="referral_count")
    )

    suspicious = duplicate_referrals[
        duplicate_referrals["referral_count"] > 10
    ]

    print("\nSuspicious high referrals:")
    print(suspicious)


if "transaction_status" in merged.columns:
    invalid_txn = merged[
        merged["transaction_status"] != "PAID"
    ]

    print("\nUnpaid referral transactions:")
    print(invalid_txn.shape)


# -------------------------------------------------
# 7. SAVE OUTPUT
# -------------------------------------------------
output_path = os.path.join(DATA_PATH, "final_referral_analysis.csv")
merged.to_csv(output_path, index=False)

print("\nSaved final dataset:", output_path)
print("Pipeline completed successfully.")
