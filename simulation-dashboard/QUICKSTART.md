# Solar Direct Drive WorkStation - Quick Start

## Installation

```bash
cd simulation-dashboard
pip install -r requirements.txt
```

## Run Application

```bash
streamlit run app/main.py
```

The application will open in your browser at http://localhost:8501

## What It Does

This engineering workstation helps design Solar Direct Drive Ice Cooling Systems by:
- Defining system components (solar, compressor, ice tank, air delivery)
- Running physics-based simulations
- Validating design feasibility
- Generating component sizing recommendations

## Architecture

- `app/models/` - Pydantic configuration models
- `app/calculators/` - Physics calculations  
- `app/simulations/` - Time-domain simulation
- `app/ui/pages/` - Streamlit UI pages
- `tests/` - Pytest test suite

## Status

✓ Foundation complete  
⚙️ Building core functionality...

Contact: SEPT Team - contact@sept.energy
