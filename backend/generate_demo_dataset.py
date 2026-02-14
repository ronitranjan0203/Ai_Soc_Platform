
import sys
import os
import pandas as pd
import numpy as np
from datetime import datetime

# Setup path to import backend modules
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from data.telemetry_generator import TelemetryGenerator
from data.attack_simulator import AttackSimulator
from config import settings

def generate_demo_dataset():
    print("Initializing Data Generator...")
    gen = TelemetryGenerator(num_endpoints=20)
    sim = AttackSimulator(gen)
    
    # 1. Generate Normal Traffic
    print("Generating Normal Traffic (1000 samples)...")
    df_normal = gen.generate_normal_traffic(num_samples=1000)
    df_normal['label'] = 'Normal'
    df_normal['attack_type'] = 'None'
    
    # 2. Generate Attack Traffic
    print("Generating Attack Traffic...")
    attacks = []
    
    # Brute Force Attack
    print(" - Simulating Brute Force...")
    seq_bf = sim.generate_attack_sequence("brute_force", duration_seconds=10)
    for point in seq_bf:
        point['label'] = 'Anomaly'
        point['attack_type'] = 'Brute Force'
        attacks.append(point)
        
    # Crypto Mining Attack
    print(" - Simulating Crypto Mining...")
    seq_crypto = sim.generate_attack_sequence("crypto_mining", duration_seconds=10)
    for point in seq_crypto:
        point['label'] = 'Anomaly'
        point['attack_type'] = 'Crypto Miner'
        attacks.append(point)

    # Convert attacks to DataFrame
    df_attacks = pd.DataFrame(attacks)
    
    # Ensure columns match
    common_cols = [c for c in df_normal.columns if c in df_attacks.columns]
    df_combined = pd.concat([df_normal[common_cols], df_attacks[common_cols]], ignore_index=True)
    
    # Fix timestamp types (ensure all are datetime)
    df_combined['timestamp'] = pd.to_datetime(df_combined['timestamp'])

    # Add timestamp for realism
    df_combined = df_combined.sort_values('timestamp')
    
    # Save to CSV
    output_file = "soc_platform_dataset.csv"
    df_combined.to_csv(output_file, index=False)
    
    print(f"\n✅ Dataset generated successfully: {output_file}")
    print(f"   - Total Rows: {len(df_combined)}")
    print(f"   - Normal Rows: {len(df_normal)}")
    print(f"   - Attack Rows: {len(df_attacks)}")
    print(f"\nYou can open '{output_file}' in Excel to show your evaluator.")

if __name__ == "__main__":
    generate_demo_dataset()
