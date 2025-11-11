import pandas as pd
import json
import glob
import os
import sys

# Automatically find all CSV files in the 'data' folder
data_folder = 'data'
csv_files = glob.glob(os.path.join(data_folder, '*.csv'))

if not csv_files:
    print("=" * 60)
    print("ERROR: No CSV files found in the 'data' folder!")
    print("=" * 60)
    print(f"Please place your CSV files in the '{data_folder}/' directory.")
    print("Then run this script again.")
    exit(1)

print(f"Found {len(csv_files)} CSV files in '{data_folder}/' folder")

print("\n" + "=" * 60)
print("CREATING ON-DEMAND LOADING STRUCTURE")
print("=" * 60)

# Create directory for data chunks
data_dir = 'playback_data_chunks'
if not os.path.exists(data_dir):
    os.makedirs(data_dir)
    print(f"Created directory: {data_dir}/")

# Store vehicle metadata
vehicle_metadata = {}

# Process each CSV file
for file_idx, csv_file in enumerate(csv_files, 1):
    filename = os.path.basename(csv_file)
    progress = (file_idx / len(csv_files)) * 100
    
    # Print progress bar at the bottom
    bar_length = 40
    filled = int(bar_length * file_idx / len(csv_files))
    bar = '█' * filled + '░' * (bar_length - filled)
    sys.stdout.write(f'\r[{bar}] {progress:.1f}% ({file_idx}/{len(csv_files)}) Processing: {filename[:30]}...')
    sys.stdout.flush()
    
    print(f"\n\nProcessing '{filename}'...")
    
    # Read CSV with semicolon delimiter
    df = pd.read_csv(
        csv_file,
        delimiter=';',
        header=None,
        names=['FFID', 'Height', 'Beladen', 'OnDuty', 'TimeStamp', 'Latitude', 'Longitude', 'Speed'],
        dtype=str
    )
    
    # Convert numeric columns
    df['Height'] = pd.to_numeric(df['Height'], errors='coerce')
    df['TimeStamp'] = pd.to_numeric(df['TimeStamp'], errors='coerce')
    df['Latitude'] = pd.to_numeric(df['Latitude'], errors='coerce')
    df['Longitude'] = pd.to_numeric(df['Longitude'], errors='coerce')
    df['Speed'] = pd.to_numeric(df['Speed'], errors='coerce')
    df['OnDuty'] = pd.to_numeric(df['OnDuty'], errors='coerce')
    
    # Filter for OnDuty == 1
    df_clean = df[df['OnDuty'] == 1].copy()
    
    if len(df_clean) == 0:
        print(f"  No 'On Duty' records found, skipping...")
        continue
    
    print(f"  Found {len(df_clean):,} 'On Duty' points")
    
    # Convert timestamp to datetime and extract date
    df_clean['DateTime'] = pd.to_datetime(df_clean['TimeStamp'], unit='ms', errors='coerce')
    df_clean['Date'] = df_clean['DateTime'].dt.strftime('%Y-%m-%d')
    
    # Get FFID (should be same for entire file)
    ffid = df_clean['FFID'].iloc[0]
    
    # Determine vehicle type based on Height
    height_values = df_clean['Height'].dropna()
    if len(height_values) == 0 or height_values.max() < 1.0:
        vehicle_type = "Tug Truck"
    else:
        vehicle_type = "Forklift"
    
    print(f"  FFID: {ffid} ({vehicle_type})")
    
    # Store vehicle metadata
    if ffid not in vehicle_metadata:
        vehicle_metadata[ffid] = {
            'type': vehicle_type,
            'dates': []
        }
    
    # Group by date and save each day to a separate file
    grouped = df_clean.groupby('Date')
    
    for date, day_data in grouped:
        # Sort by timestamp to ensure chronological order
        day_data = day_data.sort_values('TimeStamp')
        
        # Prepare data points
        points = []
        for _, row in day_data.iterrows():
            points.append({
                'TimeStamp': int(row['TimeStamp']) if pd.notna(row['TimeStamp']) else 0,
                'Latitude': float(row['Latitude']) if pd.notna(row['Latitude']) else 0.0,
                'Longitude': float(row['Longitude']) if pd.notna(row['Longitude']) else 0.0,
                'Height': float(row['Height']) if pd.notna(row['Height']) else 0.0,
                'Speed': float(row['Speed']) if pd.notna(row['Speed']) else 0.0,
                'Beladen': row['Beladen']
            })
        
        # Save to file: playback_data_chunks/{ffid}_{date}.json
        chunk_filename = f"{data_dir}/{ffid}_{date}.json"
        with open(chunk_filename, 'w') as f:
            json.dump(points, f)
        
        # Add date to metadata
        if date not in vehicle_metadata[ffid]['dates']:
            vehicle_metadata[ffid]['dates'].append(date)
        
        print(f"    {date}: {len(points):,} points")

# Clear progress bar line
print("\r" + " " * 100 + "\r", end='')

# Sort dates for each vehicle
for ffid in vehicle_metadata:
    vehicle_metadata[ffid]['dates'].sort()

# Save metadata file
metadata_filename = 'playback_metadata.json'
with open(metadata_filename, 'w') as f:
    json.dump(vehicle_metadata, f, indent=2)

print("\n" + "=" * 60)
print("SUCCESS!")
print("=" * 60)
print(f"Metadata saved to: {metadata_filename}")
print(f"Data chunks saved to: {data_dir}/")
print(f"Total vehicles: {len(vehicle_metadata)}")
print("\nVehicle Summary:")
for ffid, info in sorted(vehicle_metadata.items()):
    print(f"  {ffid} ({info['type']}): {len(info['dates'])} days")
