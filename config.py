"""Settings of the energy report."""
from pathlib import Path

DATA_FILE = Path(__file__).parent / 'data' / 'readings.csv'
OUTPUT_DIR = Path(__file__).parent / 'output'

TARIFF_EUR_KWH = 0.30        # price of one kWh, used by cost_per_meter
