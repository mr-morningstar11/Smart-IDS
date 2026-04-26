"""
Generate sample dataset for testing
This creates a synthetic dataset with similar characteristics to CICIDS 2017
"""

import pandas as pd
import numpy as np
from sklearn.datasets import make_classification

def generate_sample_dataset(n_samples=10000, output_file='data/sample_dataset.csv'):
    """
    Generate a sample dataset for intrusion detection
    
    Args:
        n_samples: Number of samples to generate
        output_file: Output CSV file path
    """
    print(f"\n🔧 Generating sample dataset with {n_samples} samples...")
    
    # Generate features
    np.random.seed(42)
    
    # Network flow features
    data = {
        'Flow Duration': np.random.randint(0, 1000000, n_samples),
        'Total Fwd Packets': np.random.randint(1, 1000, n_samples),
        'Total Backward Packets': np.random.randint(1, 500, n_samples),
        'Total Length of Fwd Packets': np.random.randint(0, 100000, n_samples),
        'Total Length of Bwd Packets': np.random.randint(0, 50000, n_samples),
        'Fwd Packet Length Max': np.random.randint(60, 1500, n_samples),
        'Fwd Packet Length Min': np.random.randint(60, 600, n_samples),
        'Bwd Packet Length Max': np.random.randint(60, 1500, n_samples),
        'Bwd Packet Length Min': np.random.randint(60, 600, n_samples),
        'Flow Bytes/s': np.random.uniform(0, 1000000, n_samples),
        'Flow Packets/s': np.random.uniform(0, 10000, n_samples),
        'Packet Length Mean': np.random.uniform(60, 1500, n_samples),
        'Packet Length Std': np.random.uniform(0, 500, n_samples),
        'Source Port': np.random.randint(1, 65535, n_samples),
        'Destination Port': np.random.choice([80, 443, 22, 21, 25, 53, 3306, 5432], n_samples),
        'Protocol': np.random.choice([6, 17, 1], n_samples),  # TCP, UDP, ICMP
    }
    
    df = pd.DataFrame(data)
    
    # Generate labels (Normal vs Attack types)
    # Attacks typically have different patterns
    
    # Let's create proportions for different classes
    # 70% Normal, 15% DoS, 5% Port Scan, 5% SQL Injection, 5% Botnet
    
    labels = np.zeros(n_samples)
    
    # Assign indices
    indices = np.arange(n_samples)
    np.random.shuffle(indices)
    
    normal_idx = int(n_samples * 0.70)
    dos_idx = normal_idx + int(n_samples * 0.15)
    port_idx = dos_idx + int(n_samples * 0.05)
    sql_idx = port_idx + int(n_samples * 0.05)
    
    idx_dos = indices[normal_idx:dos_idx]
    idx_port = indices[dos_idx:port_idx]
    idx_sql = indices[port_idx:sql_idx]
    idx_botnet = indices[sql_idx:]
    
    labels[idx_dos] = 1
    labels[idx_port] = 2
    labels[idx_sql] = 3
    labels[idx_botnet] = 4
    
    # Modify attack samples to have different characteristics
    # DoS
    df.loc[idx_dos, 'Flow Duration'] = np.random.randint(1000000, 5000000, len(idx_dos))
    df.loc[idx_dos, 'Total Fwd Packets'] = np.random.randint(1000, 10000, len(idx_dos))
    # Port Scan
    df.loc[idx_port, 'Destination Port'] = np.random.randint(1, 65535, len(idx_port))
    df.loc[idx_port, 'Flow Packets/s'] = np.random.uniform(5000, 20000, len(idx_port))
    # SQL Injection
    df.loc[idx_sql, 'Destination Port'] = 80
    df.loc[idx_sql, 'Total Length of Fwd Packets'] = np.random.randint(1000, 5000, len(idx_sql))
    # Botnet
    df.loc[idx_botnet, 'Flow Duration'] = np.random.randint(5000000, 10000000, len(idx_botnet))
    df.loc[idx_botnet, 'Total Backward Packets'] = np.random.randint(500, 2000, len(idx_botnet))
    
    df['Label'] = labels.astype(int)
    
    # Map labels to strings
    label_map = {0: 'BENIGN', 1: 'DoS', 2: 'Port Scan', 3: 'SQL Injection', 4: 'Botnet'}
    df['Label'] = df['Label'].map(label_map)
    
    # Save to CSV
    import os
    os.makedirs(os.path.dirname(output_file), exist_ok=True)
    df.to_csv(output_file, index=False)
    
    print(f"✓ Sample dataset generated: {output_file}")
    print(f"  Samples: {n_samples}")
    print(f"  Features: {len(df.columns) - 1}")
    print(f"  Normal (BENIGN): {len(df[df['Label'] == 'BENIGN'])}")
    print(f"  DoS: {len(df[df['Label'] == 'DoS'])}")
    print(f"  Port Scan: {len(df[df['Label'] == 'Port Scan'])}")
    print(f"  SQL Injection: {len(df[df['Label'] == 'SQL Injection'])}")
    print(f"  Botnet: {len(df[df['Label'] == 'Botnet'])}")
    
    return df


if __name__ == '__main__':
    # Generate sample dataset
    df = generate_sample_dataset(n_samples=10000, output_file='data/sample_dataset.csv')
    print("\n✓ Sample dataset ready for training!")
    print("  You can use this dataset to test the system.")
    print("  Run: python train_and_evaluate.py data/sample_dataset.csv")

