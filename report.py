"""Print the weekly energy report. Run: python report.py"""
import analysis

SECTIONS = [
    ('Total kWh per meter', analysis.total_per_meter),
    ('Daily totals', analysis.daily_totals),
    ('Peak quarter per meter', analysis.peak_quarter),
    ('Night share (%)', analysis.night_share),
    ('Weekday vs weekend', analysis.weekday_vs_weekend),
    ('Missing readings', analysis.missing_report),
    ('Cost per meter (euro)', analysis.cost_per_meter),
    ('Hourly profile', analysis.hourly_profile),
    ('Daily chart', analysis.plot_daily),
]


def main():
    readings = analysis.load_readings()
    done = 0
    for title, function in SECTIONS:
        print(f'\n=== {title} ===')
        try:
            print(function(readings))
            done += 1
        except NotImplementedError as error:
            print(f'(not implemented yet - {error})')
    print(f'\n{done} of {len(SECTIONS)} sections ready.')


if __name__ == '__main__':
    main()
