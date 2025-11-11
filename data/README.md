# Data Folder

## Instructions

Place your CSV files in this folder. The files should be:

- **Format**: Semicolon-delimited (`;`)
- **Columns** (no header row):
  1. FFID (vehicle ID)
  2. Height
  3. Beladen (loaded status)
  4. OnDuty (1 = active, 0 = inactive)
  5. TimeStamp (milliseconds)
  6. Latitude
  7. Longitude
  8. Speed

## Example

Your CSV files should look like this:

```
a3315a74;0.0;False;1;1704067200000;50.12345;8.67890;5.2
a3315a74;0.0;False;1;1704067202000;50.12346;8.67891;5.3
...
```

## Usage

1. Place your CSV files here
2. Run the data processing script: `python3 playback_data_split.py`
3. Open `playback_tool_multi.html` in your browser
