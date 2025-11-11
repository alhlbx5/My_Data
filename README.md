# 🚗 My_Data Vehicle GPS Tracking & Playback Tool

A browser-based visualization tool for tracking and replaying vehicle GPS data (forklifts, tug trucks, etc.) on an interactive map.

## ✨ Features

- 🗺️ Interactive map-based playback with Leaflet.js
- 🚀 Optimized for large datasets (on-demand chunk loading)
- 🚜 Automatic vehicle type detection (Forklift vs Tug Truck)
- 📅 Per-vehicle, per-day data organization
- ⏯️ Playback controls with adjustable speed
- 📊 Real-time vehicle stats (speed, height, load status)
- 🏷️ **NEW:** Friendly vehicle names (Forklift 1-16, Truck 1-4)
- 📏 **NEW:** Distance tracking in meters for each vehicle
- 🎯 **NEW:** Popup modal for easy vehicle selection

## � System Requirements

- **Operating System:** Linux, macOS, or Windows
- **Python:** 3.7 or higher (3.13+ recommended)
- **Dependencies:** pandas library
- **Browser:** Modern web browser (Chrome, Firefox, Safari, Edge)
- **Disk Space:** Depends on your CSV data size (typically 2-3x the CSV size)

## �🚀 Quick Start

### Prerequisites

**Required:**
- Python 3.7 or higher (3.13+ recommended)
- pandas library

**Installation Steps:**

1. **Check Python installation:**
   ```bash
   python3 --version
   # or
   python --version
   ```
   
   **Expected output:** `Python 3.x.x` (where x is 7 or higher)
   
   If not installed, install Python from [python.org](https://www.python.org/downloads/)

2. **Install pandas:**
   ```bash
   # Option 1: Using pip3 (recommended for most systems)
   pip3 install pandas
   
   # Option 2: Using pip
   pip install pandas
   
   # Option 3: Using project dependencies
   pip3 install -e .
   ```

3. **Verify installation:**
   ```bash
   python3 -c "import pandas; print(f'pandas {pandas.__version__} installed successfully')"
   ```
   
   **Expected output:** `pandas X.X.X installed successfully`

### Option A: Automated Start (Recommended)

```bash
./start.sh
```

This script will:
1. Detect Python (python3 or python)
2. Check for CSV files in `data/`
3. Process the data automatically
4. Start the web server
5. Display the URL to open in your browser

**Open your browser to:** `http://localhost:8000/playback_tool_multi.html`

### Option B: Manual Step-by-Step

### Step 1: Add Your Data

Place your CSV files in the `data/` folder. 

**CSV Format Required:**
- Delimiter: semicolon (`;`)
- No header row
- 8 columns: `FFID, Height, Beladen, OnDuty, TimeStamp, Latitude, Longitude, Speed`

**Example:**
```csv
a3315a74;0.0;False;1;1704067200000;50.12345;8.67890;5.2
a3315a74;0.0;False;1;1704067202000;50.12346;8.67891;5.3
```

### Step 2: Process the Data

Run the processing script to generate optimized data chunks:

```bash
# Use python3 or python depending on your system
python3 playback_data_split.py
# or
python playback_data_split.py
```

This creates:
- `playback_data_chunks/` - Individual JSON files per vehicle per day
- `playback_metadata.json` - Vehicle catalog and date ranges

### Step 3: Launch the Viewer

Start a local web server (required for loading JSON files):

```bash
# Use python3 or python depending on your system
python3 -m http.server 8000
# or
python -m http.server 8000
```

**Keep this terminal window open!** You should see:
```
Serving HTTP on 0.0.0.0 port 8000 (http://0.0.0.0:8000/) ...
```

Open your browser and navigate to:
```
http://localhost:8000/playback_tool_multi.html
```

### Step 4: View Your Data

**Popup will appear automatically!**

1. **Select a date** from the dropdown
2. **Check the vehicles** you want to watch (e.g., "Forklift 1", "Truck 3")
   - Use "Select All" / "Deselect All" buttons for quick selection
3. Click **"Load & Start"**
4. Watch the vehicles move on the map!
5. **Monitor real-time data** in the right sidebar:
   - Distance traveled (in meters)
   - Current speed
   - Load status
   - Height (forklifts)
6. **Control playback:**
   - Play/Pause
   - Adjust speed (0.1x to 10x)
   - Step forward/backward
   - Drag time slider

**To change vehicles:** Click "Change Vehicles" button at the top

### Step 5: When Done

Press `Ctrl+C` in the terminal to stop the server

## 🆕 First Time Setup (Complete Guide)

If this is your first time setting up the tool on a new PC, follow these steps:

### 1. Install Python

**Check if Python is installed:**
```bash
python3 --version
```

**If not installed:**
- **Ubuntu/Debian:** `sudo apt install python3 python3-pip`
- **macOS:** `brew install python3` or download from [python.org](https://www.python.org/downloads/)
- **Windows:** Download from [python.org](https://www.python.org/downloads/) and check "Add Python to PATH"

### 2. Install Dependencies

```bash
# Navigate to project directory
cd /path/to/data_logistic

# Install pandas
pip3 install pandas

# Verify installation
python3 -c "import pandas; print('✅ pandas installed')"
```

### 3. Add Your Data

```bash
# Copy your CSV files to the data folder
cp /path/to/your/csvs/*.csv data/

# Verify files are in place
ls data/*.csv
```

### 4. Make Start Script Executable (Linux/macOS only)

```bash
chmod +x start.sh
```

### 5. Run the Tool

```bash
./start.sh
```

The script will:
- ✅ Detect Python automatically
- ✅ Find all CSV files
- ✅ Process the data
- ✅ Start the web server
- ✅ Display the URL to open

### 6. Open in Browser

**IMPORTANT:** Keep the terminal open! The server must keep running.

Open your browser and go to:
```
http://localhost:8000/playback_tool_multi.html
```

**If you see a cached version:**
- Press `Ctrl+Shift+R` (Windows/Linux) or `Cmd+Shift+R` (Mac) to hard refresh
- Or open in private/incognito mode

You should see:
- ✅ Vehicle selector with checkboxes (select one or many)
- ✅ Date selector
- ✅ Interactive map
- ✅ Playback controls (Play, Pause, Speed)

**Done!** 🎉

### ⚠️ Important Notes

- **Keep the terminal window open** - Closing it stops the server
- The server must be running for the tool to work
- You'll see `Serving HTTP on 0.0.0.0 port 8000` when it's running
- Press `Ctrl+C` in the terminal to stop the server when done

## 📁 Project Structure

```
data_logistic/
├── data/                          # Place your CSV files here
│   └── README.md                 # Data format instructions
├── playback_data_chunks/         # Generated (not in git)
├── playback_metadata.json        # Generated (not in git)
├── playback_data_split.py        # Data processor script
├── playback_tool_multi.html      # Multi-vehicle viewer
├── start.sh                      # Quick start launcher
├── pyproject.toml                # Python dependencies
├── README.md                     # This file (user guide)
├── TECHNICAL.md                  # Deep technical documentation
└── QUICK_REFERENCE.md            # One-page cheat sheet
```

## 📚 Documentation

- **README.md** (this file) - User guide and getting started
- **TECHNICAL.md** - Architecture, code walkthrough, API reference
- **QUICK_REFERENCE.md** - One-page cheat sheet for quick lookup
## 🛠️ The Tool

### Multi-Vehicle Playback Viewer (`playback_tool_multi.html`)
- ✅ View **multiple** vehicles simultaneously
- ✅ **Popup modal** for vehicle selection (appears on startup)
- ✅ **Friendly names**: Forklift 1-16, Truck 1-4 (instead of hex IDs)
- ✅ **Distance tracking**: See meters traveled for each vehicle in real-time
- ✅ Select vehicles with checkboxes (one or many)
- ✅ Compare routes and timing
- ✅ Color-coded paths for each vehicle
- ✅ Time-synchronized playback
- ✅ Adjustable playback speed (0.1x to 10x)
- ✅ Satellite and street view toggle
- 📍 URL: `http://localhost:8000/playback_tool_multi.html`

**Vehicle Cards Show:**
- Vehicle friendly name (e.g., "Forklift 1", "Truck 3")
- Original ID for reference
- **Distance traveled in meters**
- Current speed
- Load status
- Height (for forklifts)
- GPS coordinates
- Progress through route

## 🔧 Data Processing Details

The `playback_data_split.py` script:

1. **Scans** the `data/` folder for CSV files
2. **Filters** for OnDuty = 1 (active vehicles only)
3. **Detects** vehicle types based on height data:
   - Forklift: Height > 1.0m
   - Tug Truck: Height ≈ 0 or < 1.0m
4. **Splits** data by vehicle ID and date
5. **Outputs** optimized JSON chunks

## ❗ Troubleshooting

| Issue | Solution |
|-------|----------|
| `ERR_CONNECTION_REFUSED` or "can't reach localhost" | The server isn't running. Run `./start.sh` first and keep the terminal open |
| `python: command not found` | Use `python3` instead of `python`, or create an alias: `alias python=python3` |
| `No module named 'pandas'` | Install pandas: `pip3 install pandas` or `pip install pandas` |
| No vehicles shown in viewer | Run `python3 playback_data_split.py` first |
| "Failed to load metadata" error | Ensure `playback_metadata.json` exists in the root directory |
| Empty map | Check that your CSV files are in `data/` folder |
| Blank page | Make sure you're using a local server (`python3 -m http.server 8000`) |
| `./start.sh: Permission denied` | Run `chmod +x start.sh` to make it executable |
| Server stops immediately | Don't close the terminal - the server needs to keep running |
| Port 8000 already in use | Stop other servers: `lsof -ti:8000 \| xargs kill -9` or use a different port |

## 🔒 Privacy & Data

- All CSV and JSON data files are excluded from git (see `.gitignore`)
- Data stays local on your machine
- No data is sent to external servers

## 📝 CSV Column Details

| Column | Type | Description |
|--------|------|-------------|
| FFID | String | Vehicle identifier |
| Height | Float | Forklift mast height (meters) |
| Beladen | Boolean | Load status (True/False) |
| OnDuty | Integer | Active status (1 = active, 0 = inactive) |
| TimeStamp | Integer | Unix timestamp in milliseconds |
| Latitude | Float | GPS latitude |
| Longitude | Float | GPS longitude |
| Speed | Float | Vehicle speed |

## � How It Works - Technical Overview

### Architecture

```
┌─────────────┐     ┌──────────────────┐     ┌─────────────────┐
│   CSV Files │────▶│  Python Processor │────▶│  JSON Chunks    │
│  (data/)    │     │  (split script)   │     │  (optimized)    │
└─────────────┘     └──────────────────┘     └─────────────────┘
                                                       │
                                                       ▼
                                              ┌─────────────────┐
                                              │  HTML Viewer    │
                                              │  (web browser)  │
                                              └─────────────────┘
```

### 📁 File Structure Explained

#### **Input Files**
- **`data/*.csv`** - Your raw GPS data files
  - Format: Semicolon-delimited (`;`)
  - 8 columns: FFID, Height, Beladen, OnDuty, TimeStamp, Latitude, Longitude, Speed
  - One file per vehicle (20 vehicles total: 16 forklifts, 4 trucks)

#### **Processing Script**
- **`playback_data_split.py`** - Data processor (Python)
  - **Purpose**: Convert large CSV files into optimized chunks
  - **Input**: Reads all CSV files from `data/` folder
  - **Output**: 
    - `playback_data_chunks/{vehicle_id}_{date}.json` - One file per vehicle per day
    - `playback_metadata.json` - Index of all vehicles and dates
  
  **What it does:**
  1. Scans `data/` folder for CSV files
  2. Filters for OnDuty = 1 (active vehicles only)
  3. Detects vehicle type (Forklift vs Truck) by height data
  4. Groups data by vehicle ID and date
  5. Saves each day separately for on-demand loading

#### **Generated Files**
- **`playback_data_chunks/`** directory
  - Contains: 100s of small JSON files (one per vehicle per day)
  - Example: `5a446af4_2025-08-18.json` = Forklift 5 on Aug 18
  - Size: ~50-200 KB per file (vs 60+ MB raw CSV)
  - **Why chunks?** Browser only loads the data you need, not everything

- **`playback_metadata.json`** - Master index
  ```json
  {
    "5a446af4": {
      "type": "Forklift",
      "dates": ["2025-08-18", "2025-08-19", ...]
    },
    "46f2a9fe": {
      "type": "Tug Truck",
      "dates": ["2025-08-25", ...]
    }
  }
  ```

#### **Visualization Tool**
- **`playback_tool_multi.html`** - The viewer (HTML + JavaScript)
  - Self-contained single file
  - Uses Leaflet.js for maps
  - Loads data via AJAX/fetch
  - No backend server needed (just serves files)

### 🔧 How the HTML Tool Works

#### **Vehicle Name Mapping** (Lines ~200-220)
```javascript
const vehicleFriendlyNames = {
    '06394b06': 'Forklift 1',
    '13e4e55d': 'Forklift 2',
    ...
    '46f2a9fe': 'Truck 1',
    ...
};
```
Converts hex IDs to human-readable names.

#### **Distance Calculation** (Lines ~225-245)
```javascript
function calculateDistance(lat1, lon1, lat2, lon2) {
    // Haversine formula
    // Calculates distance between two GPS points in meters
    const R = 6371e3; // Earth's radius
    // ... math to get meters
}
```
Used to track how far each vehicle has traveled.

#### **Data Loading Flow**
1. **Startup** → Modal popup appears
2. **Select date** → Fetches `playback_metadata.json`
3. **Shows available vehicles** → Filtered by selected date
4. **User selects vehicles** → Checks boxes (e.g., Forklift 1, Truck 3)
5. **Click "Load & Start"**:
   ```javascript
   // For each selected vehicle:
   fetch(`playback_data_chunks/${ffid}_${date}.json`)
   ```
6. **Data loaded** → Creates markers and polylines on map
7. **Play button** → Animation loop updates positions

#### **Animation System**
```javascript
// Runs at ~20 FPS, adjusted by speed selector
function animationLoop(timestamp) {
    // For each vehicle:
    //   1. Move to next GPS point
    //   2. Update marker position
    //   3. Draw path (polyline)
    //   4. Calculate distance traveled
    //   5. Update info card
}
```

#### **Key JavaScript Objects**
```javascript
vehicles = {
    '5a446af4': {
        data: [...],           // All GPS points for this day
        idx: 0,                // Current position in array
        marker: L.marker(),    // Map marker (dot)
        polyline: L.polyline(), // Path drawn so far
        color: '#ef4444',      // Unique color
        friendlyName: 'Forklift 5',
        type: 'Forklift',
        totalDistance: 1250.5  // Meters traveled
    }
}
```

### 📊 Data Flow Example

**User wants to see Forklift 1 and Truck 3 on Aug 18, 2025:**

```
1. User opens browser → playback_tool_multi.html loads
2. Page fetches playback_metadata.json
3. User selects date "2025-08-18" in modal
4. Tool filters: Shows vehicles available on that date
5. User checks: "Forklift 1" (06394b06) and "Truck 3" (c0e45e36)
6. Clicks "Load & Start"
7. Browser fetches:
   - playback_data_chunks/06394b06_2025-08-18.json (~150 KB)
   - playback_data_chunks/c0e45e36_2025-08-18.json (~120 KB)
8. Map shows both vehicles at starting positions
9. User clicks Play → Animation begins
10. Info cards update every frame:
    - Distance: 0m → 150m → 320m ...
    - Speed, height, load status
```

### 🎨 UI Components

#### **Modal Popup** (Lines 21-71 in HTML)
- Appears on page load
- Date selector
- Vehicle grid with checkboxes
- Select All / Deselect All buttons
- Load button (enabled when vehicles selected)

#### **Control Panel** (Lines 73-180)
- Date display (current selection)
- Speed selector (0.1x - 10x)
- Play/Pause/Reset/Step buttons
- Time slider
- Map view toggle (Satellite/Street)

#### **Map** (Lines 182-185)
- Leaflet.js map
- Satellite imagery (ESRI)
- Street view (OpenStreetMap)
- Vehicle markers (colored dots)
- Path trails (polylines)

#### **Info Panel** (Lines 187-210)
- Current time display
- Vehicle cards (one per vehicle):
  - Friendly name + ID
  - **Distance traveled (meters)**
  - Speed
  - Load status
  - Height (forklifts only)
  - GPS coordinates
  - Progress (X / Total points)

### 🔐 Vehicle ID Mapping

We have **20 vehicles** total:

**16 Forklifts:**
```
06394b06 → Forklift 1      8ff9320e → Forklift 9
13e4e55d → Forklift 2      98c3804e → Forklift 10
2993457c → Forklift 3      a3315a74 → Forklift 11
39559d5a → Forklift 4      d3446ef6 → Forklift 12
5a446af4 → Forklift 5      d6d5bfa3 → Forklift 13
63ec02d6 → Forklift 6      d88bfaa3 → Forklift 14
713ffecd → Forklift 7      f092e16f → Forklift 15
8ec4934b → Forklift 8      ffd43497 → Forklift 16
```

**4 Tug Trucks:**
```
46f2a9fe → Truck 1         c0e45e36 → Truck 3
541435ba → Truck 2         f28ba89e → Truck 4
```

### 🧪 Testing & Debugging

**Check if data is processed:**
```bash
ls -lh playback_data_chunks/*.json | wc -l
# Should show ~200-400 files
```

**Check metadata:**
```bash
cat playback_metadata.json | python3 -m json.tool | head -20
```

**Test distance calculation:**
Open browser console (F12) and run:
```javascript
calculateDistance(50.1234, 8.5678, 50.1235, 8.5679);
// Returns distance in meters
```

**Check what's loaded:**
```javascript
console.log(vehicles);
// Shows all loaded vehicle data
```

### ⚡ Performance

- **Why chunks?** Loading one 60MB CSV freezes browser
- **Chunks:** Load only what you need (200KB per vehicle/day)
- **Multiple vehicles:** Browser loads them in sequence
- **Animation:** Uses requestAnimationFrame (smooth 60 FPS)
- **Memory:** Clears old vehicles when loading new ones

### 🔄 Workflow Summary

```
CSV (Raw) → Python (Process) → JSON (Chunks) → JavaScript (Display)
  60MB    →    Split & Filter   →    200KB    →    Interactive Map
```

## �🤝 Contributing

This tool is designed to work out-of-the-box. Simply:
1. Add your data to `data/`
2. Run the processor
3. Open the viewer

No configuration needed!

---

## 📌 Quick Reference Card

### Essential Commands

```bash
# First time setup
pip3 install pandas
chmod +x start.sh

# Run the tool (KEEP TERMINAL OPEN!)
./start.sh

# Or manually
python3 playback_data_split.py
python3 -m http.server 8000  # Keep this running!

# Stop the server
# Press Ctrl+C in the terminal
```

### File Locations & URLs

- **Your CSV files:** `data/*.csv`
- **Generated data:** `playback_data_chunks/` and `playback_metadata.json`
- **Viewer:** `http://localhost:8000/playback_tool_multi.html`

### Common Issues

| Problem | Quick Fix |
|---------|-----------|
| **Can't reach localhost** | **Run `./start.sh` and keep terminal open!** |
| Seeing old/cached version | Press `Ctrl+Shift+R` for hard refresh or use incognito mode |
| `python: command not found` | Use `python3` instead |
| `No module named 'pandas'` | Run `pip3 install pandas` |
| No CSV files found | Put CSV files in `data/` folder |
| Script not executable | Run `chmod +x start.sh` |
| Server stops working | Terminal was closed - run `./start.sh` again |

### Support

For issues or questions, check the Troubleshooting section above or review the `data/README.md` for CSV format requirements.

---

## 💡 Frequently Asked Questions (Technical)

### **Q: How does the tool know if a vehicle is a Forklift or Truck?**
**A:** The Python script checks the `Height` column:
- If max height > 1.0 meter → **Forklift** (has lifting capability)
- If max height ≈ 0 or < 1.0 → **Tug Truck** (no lifting)

### **Q: Why split data into chunks instead of one big file?**
**A:** Performance and memory:
- **One big file**: 60+ MB, browser loads everything, slow, memory heavy
- **Chunks**: 100-200 KB per day, load only what you need, fast

### **Q: Can I add more vehicles?**
**A:** Yes! Just:
1. Add CSV files to `data/` folder
2. Run `python3 playback_data_split.py`
3. Update `vehicleFriendlyNames` in the HTML (lines 200-220)
4. Refresh browser

### **Q: How is distance calculated?**
**A:** Haversine formula:
```javascript
// Calculates great-circle distance between GPS points
distance = R × c
// Where R = Earth radius (6371 km)
// c = angular distance in radians
```
Accurate for short distances (<few km), which is perfect for warehouse/facility tracking.

### **Q: What if vehicles have different amounts of data?**
**A:** The animation handles this:
- Each vehicle has its own `idx` (current position)
- Slider represents the longest route
- Shorter routes finish early and stop
- All vehicles stay time-synchronized

### **Q: Can I view data from multiple dates?**
**A:** Not simultaneously. You must:
1. Select one date
2. Load vehicles for that date
3. To change date: Click "Change Vehicles" and select new date

### **Q: Why does the tool need a web server?**
**A:** Browser security (CORS policy):
- Can't load local files directly with `file:///`
- Simple HTTP server bypasses this restriction
- `python3 -m http.server` provides minimal server

### **Q: What technologies are used?**
**A:**
- **Backend**: Python 3 + pandas (data processing)
- **Frontend**: Vanilla JavaScript (no frameworks)
- **Maps**: Leaflet.js + ESRI/OSM tiles
- **UI**: Tailwind CSS (utility-first styling)
- **Icons**: Font Awesome 6

### **Q: How do I customize vehicle colors?**
**A:** Edit the `colors` array in HTML (line ~195):
```javascript
const colors = [
    '#ef4444',  // red
    '#3b82f6',  // blue
    '#10b981',  // green
    // Add more hex colors...
];
```

### **Q: Can I export the paths?**
**A:** Not built-in, but you can:
1. Open browser console (F12)
2. Run: `console.log(JSON.stringify(vehicles))`
3. Copy output → Save as JSON
4. Or modify HTML to add export button

### **Q: What's the OnDuty filter?**
**A:** CSV column that indicates if vehicle is active:
- `OnDuty = 1` → Vehicle is working (included in playback)
- `OnDuty = 0` → Vehicle is off/idle (excluded)
This filters out parking time and focuses on actual operations.

### **Q: How much disk space do I need?**
**A:**
- **Input**: 20 CSV files × 60-80 MB = ~1.5 GB
- **Output**: Chunks = ~200-400 MB (compressed data)
- **Total**: ~2 GB free space recommended

### **Q: Can this work offline?**
**A:** Almost:
- ✅ HTML/JS/CSS files work offline
- ✅ Your data (JSON chunks) is local
- ❌ Map tiles need internet (loaded from ESRI/OSM servers)
- **Solution**: Download offline map tiles or use cached tiles

### **Q: Why friendly names instead of IDs?**
**A:** User experience:
- "Forklift 5" is easier to remember than "5a446af4"
- Helps in presentations and discussions
- Original ID still shown for technical reference
