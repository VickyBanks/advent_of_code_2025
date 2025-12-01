# In utils/functions.py
from aocd import get_data
from datetime import datetime
import os
import sys
from pathlib import Path

def get_advent_data(day: int, year: int = None) -> str:
    """Download input data for a specific Advent of Code day."""
    if not 1 <= day <= 25:
        raise ValueError("Day must be between 1 and 25")
    
    if year is None:
        current_date = datetime.now()
        year = current_date.year if current_date.month == 12 else current_date.year - 1
            
    try:
        # Get the data
        data = get_data(day=day, year=year)
        
        # Get project root directory (2 levels up from this file)
        root_dir = Path(__file__).parent.parent
        
        # Create inputs directory for the year
        input_dir = root_dir / "inputs" / str(year)
        input_dir.mkdir(parents=True, exist_ok=True)
        
        # Save to file
        filename = input_dir / f"day_{day:02d}_input.txt"
        filename.write_text(data)
            
        print(f"Successfully downloaded data to {filename}")
        print(f"Here is a preview to visualise the structure:")
        print(data[:20])
        return data
        
    except Exception as e:
        print(f"Error downloading data: {e}", file=sys.stderr)
        return None