# Customer Implementation Health Analyzer (CIHA)

An automated audit system that validates partner tracking implementations and flags broken setups before revenue is impacted.

## Problem
Large advertisers often misconfigure conversion tracking:
- Missing conversion IDs
- Inactive tags
- Incorrect event mapping

This causes under-reported conversions and lost revenue.

## Solution
CIHA ingests partner implementation data and:
- Assigns health scores (0–100)
- Classifies severity (OK / HIGH / CRITICAL)
- Generates actionable remediation recommendations

## Tech Stack
Python, Pandas, SQL

## How to Run
pip3 install -r requirements.txt  
python3 ciha_validator.py

## Outcome
Simulates how Google gTech audits partner implementations at scale.
