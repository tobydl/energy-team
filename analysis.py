"""Analysis functions of the energy report.

Every function that raises NotImplementedError is one GitHub issue: pick an issue, implement the function on a
branch, and open a pull request. Change only the body of your own function.
"""
import pandas as pd

from config import DATA_FILE, OUTPUT_DIR, TARIFF_EUR_KWH


def load_readings(path=DATA_FILE):
    """The quarter-hour readings: meter_id, timestamp, kwh (a missing reading is NaN)."""
    return pd.read_csv(path, sep=';', decimal=',', parse_dates=['timestamp'])


def total_per_meter(readings):
    """Total kWh per meter for the whole week, largest first (an example of a finished function)."""
    return readings.groupby('meter_id')['kwh'].sum().sort_values(ascending=False).round(1)


def daily_totals(readings):
    """kWh per day (rows) and meter (columns), rounded to 1 decimal."""
    raise NotImplementedError('issue: daily totals')


def peak_quarter(readings):
    """For every meter (index): the timestamp and the kWh of its highest quarter (columns timestamp, kwh)."""
    raise NotImplementedError('issue: peak quarter')


def night_share(readings):
    """Per meter: the share of its kWh used between 22:00 and 07:00, in percent, rounded to 1 decimal."""
    raise NotImplementedError('issue: night share')


def weekday_vs_weekend(readings):
    """Per meter (index): the mean kWh per day on weekdays and on weekend days (columns weekday, weekend)."""
    raise NotImplementedError('issue: weekday vs weekend')


def missing_report(readings):
    """Per meter: the number of missing readings, only meters with at least one, largest first."""
    raise NotImplementedError('issue: missing readings')


def cost_per_meter(readings):
    """Per meter: the cost of the week in euro (total kWh x TARIFF_EUR_KWH), rounded to 2 decimals."""
    raise NotImplementedError('issue: cost per meter')


def hourly_profile(readings):
    """The mean kWh per quarter for every hour of the day (0 - 23), over all meters and days."""
    raise NotImplementedError('issue: hourly profile')


def plot_daily(readings):
    """Save a line chart of daily_totals as output/daily.png and return the path of the file."""
    raise NotImplementedError('issue: daily chart')
