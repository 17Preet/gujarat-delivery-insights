import csv
from datetime import date, timedelta
from random import Random

def generate():
    rng = Random(42)
    rows = []
    for i in range(12000):
        city = rng.choice(['Ahmedabad', 'Surat', 'Vadodara', 'Rajkot'])
        day = date(2026, 1, 1) + timedelta(days=rng.randrange(181))
        slot = rng.choice(['Morning', 'Afternoon', 'Evening'])
        cancelled = rng.random() < 0.06
        delay = 10 if city == 'Ahmedabad' and slot == 'Evening' else 0
        minutes = '' if cancelled else max(5, round(rng.gauss(21 + delay, 7)))
        rows.append([i+1, day, city, slot, rng.randint(90, 1400),
                     'Cancelled' if cancelled else 'Delivered', 30, minutes])
    with open('orders.csv', 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow('id day city slot amount status promise minutes'.split())
        writer.writerows(rows + rows[:25])

if __name__ == '__main__':
    generate()
