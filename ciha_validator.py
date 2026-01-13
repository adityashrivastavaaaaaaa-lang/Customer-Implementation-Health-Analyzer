import pandas as pd
import sys

def health_score(row):
    """
    Calculates health score based on partner data.
    Start with 100.
    - Missing conversion_id: -40
    - tag_status not active: -30
    - events_mapped not yes: -30
    """
    score = 100
    recommendations = []

    # Rule 1: Missing Conversion ID
    if pd.isna(row['conversion_id']) or str(row['conversion_id']).strip() == '':
        score -= 40
        recommendations.append("Fix: Add missing Conversion ID")
    
    # Rule 2: Tag Status
    if row['tag_status'] != 'active':
        score -= 30
        recommendations.append("Fix: Activate tracking tags")
        
    # Rule 3: Events Mapped
    if row['events_mapped'] != 'yes':
        score -= 30
        recommendations.append("Fix: Map conversion events correctly")
        
    return pd.Series([score, "; ".join(recommendations)])

def main():
    try:
        # Step 1: Read partner implementation CSV
        input_file = "partner_data.csv"
        print(f"Loading data from {input_file}...")
        df = pd.read_csv(input_file)
        
        # Step 2 & 3 & 4: Validate, Flag, Generate Score
        print("Analyzing partner implementation health...")
        df[['health_score', 'recommendations']] = df.apply(health_score, axis=1)
        
        # Determine Status
        df['status'] = df['health_score'].apply(lambda x: "CRITICAL" if x < 50 else "OK")
        
        # Step 5: Output partner-wise recommendations
        print("\n--- HEALTH AUDIT REPORT ---")
        display_cols = ['partner_id', 'health_score', 'status', 'recommendations']
        
        # Format for display: Left align
        print(df[display_cols].to_string(index=False))
        
        # Summary Statistics
        avg_score = df['health_score'].mean()
        critical_count = df[df['status'] == 'CRITICAL'].shape[0]
        
        print(f"\nAverage Health Score: {avg_score:.1f}")
        print(f"Partners needing attention: {critical_count}")
        
    except FileNotFoundError:
        print("Error: partner_data.csv not found.")
        sys.exit(1)
    except Exception as e:
        print(f"An error occurred: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
