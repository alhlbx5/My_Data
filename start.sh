#!/bin/bash

# Vehicle GPS Tracking Tool - Quick Start Script

echo "🚗 Vehicle GPS Tracking & Playback Tool"
echo "========================================"
echo ""

# Check if data folder has CSV files
csv_count=$(find data/ -name "*.csv" 2>/dev/null | wc -l)

if [ $csv_count -eq 0 ]; then
    echo "❌ No CSV files found in data/ folder"
    echo ""
    echo "Please add your CSV files to the data/ folder first:"
    echo "  1. Place your semicolon-delimited CSV files in data/"
    echo "  2. Run this script again"
    echo ""
    echo "See data/README.md for CSV format details."
    exit 1
fi

echo "✅ Found $csv_count CSV file(s) in data/ folder"
echo ""

# Detect Python command (python3 or python)
if command -v python3 &> /dev/null; then
    PYTHON_CMD="python3"
elif command -v python &> /dev/null; then
    PYTHON_CMD="python"
else
    echo "❌ Python not found! Please install Python 3.7 or higher."
    exit 1
fi

echo "Using: $PYTHON_CMD"
echo ""

# Check if data has been processed and is valid
needs_processing=false

if [ ! -f "playback_metadata.json" ] || [ ! -d "playback_data_chunks" ]; then
    needs_processing=true
    echo "⚠️  Missing metadata or chunks folder"
else
    # Check if chunks exist
    chunk_count=$(find playback_data_chunks/ -name "*.json" 2>/dev/null | wc -l)
    if [ $chunk_count -eq 0 ]; then
        needs_processing=true
        echo "⚠️  Chunks folder is empty"
    else
        # Check if metadata contains all expected vehicles
        # Count unique FFIDs in metadata and chunks
        if [ -f "playback_metadata.json" ]; then
            metadata_vehicles=$(grep -o '"[a-f0-9]\{8\}"' playback_metadata.json 2>/dev/null | sort -u | wc -l)
            chunk_vehicles=$(ls playback_data_chunks/*.json 2>/dev/null | sed 's/.*\///;s/_.*$//' | sort -u | wc -l)
            
            if [ $metadata_vehicles -ne $csv_count ] || [ $chunk_vehicles -ne $csv_count ]; then
                echo "⚠️  Mismatch: Found $csv_count CSV files, but metadata has $metadata_vehicles vehicles and chunks have $chunk_vehicles"
                needs_processing=true
            fi
        fi
        
        # Also check if CSV files are newer than metadata
        if [ "$needs_processing" = false ]; then
            newest_csv=$(find data/ -name "*.csv" -type f -printf '%T@\n' 2>/dev/null | sort -n | tail -1)
            metadata_time=$(stat -c '%Y' playback_metadata.json 2>/dev/null || echo "0")
            
            if (( $(echo "$newest_csv > $metadata_time" | bc -l 2>/dev/null || echo "1") )); then
                echo "⚠️  CSV files are newer than processed data"
                needs_processing=true
            fi
        fi
    fi
fi

if [ "$needs_processing" = true ]; then
    echo "📊 Processing data..."
    $PYTHON_CMD playback_data_split.py
    
    if [ $? -ne 0 ]; then
        echo "❌ Data processing failed"
        exit 1
    fi
    echo ""
else
    chunk_count=$(find playback_data_chunks/ -name "*.json" 2>/dev/null | wc -l)
    echo "✅ Data already processed ($chunk_count chunk files found)"
    echo ""
fi

# Start the web server
echo "🌐 Starting web server on http://localhost:8000"
echo ""
echo "Open your browser and visit:"
echo "  → http://localhost:8000/playback_tool_multi.html"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

$PYTHON_CMD -m http.server 8000
