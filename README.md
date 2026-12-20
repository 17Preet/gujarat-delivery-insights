# Gujarat delivery insights

Which city and shift should an operations team investigate first? This interactive dashboard compares four cities over January–June 2026. Open **index.html** in a browser. Select Evening and compare Ahmedabad with Surat. Use Reset to restore all 12,000 orders.

## Results from simulated data

| Evening deliveries | Late | Delivered | Late rate |
|---|---:|---:|---:|
| Ahmedabad | 492 | 914 | 53.8% |
| Rajkot | 85 | 946 | 9.0% |
| Vadodara | 85 | 972 | 8.7% |
| Surat | 68 | 900 | 7.6% |

Ahmedabad's evening rate exceeds its morning rate (67/894, 7.5%) by 46.3 percentage points. The generator intentionally adds ten minutes to Ahmedabad evenings. These figures describe the simulation only. For a real investigation, collect dispatch wait times, route lengths and rider availability, then compare similar routes before changing staffing.

## Method

1. generate.py creates 12,000 orders and repeats 25 records with seed 42. All amounts are INR.
2. analyse.py uses pandas to remove exact duplicates, check IDs and validate delivery times. Cancelled orders have no delivery time.
3. metrics.sql aggregates in SQLite by city, month and slot. A late delivery exceeds the promise. Exactly 30 minutes is on time.
4. JavaScript sums late counts and delivered counts before dividing. This weights groups by size. Delivered sales exclude 767 cancellations and total ₹83,81,260.
5. summary.csv contains the grouped totals. index.html embeds them for offline use. Edit template.html before rebuilding.

## Reproduce in a terminal in this folder

Use Python 3.10+ and run without optimization so validation assertions are enabled.

```sh
python -m pip install -r requirements.txt
python generate.py
python analyse.py
python -m unittest -v
```

The generator overwrites orders.csv. Use only the bundled synthetic data. To explore further, change the evening delay in generate.py from 10 to 5, rebuild and compare. The baseline regression test expects the original seed and delay.
