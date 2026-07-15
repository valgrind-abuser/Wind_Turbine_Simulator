import csv
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from collections import defaultdict
import numpy as np


def load_specs(path):
    specs = {}
    with open(path, 'r') as f:
        for row in csv.DictReader(f):
            specs[row['turbine_id']] = {
                k: float(v) if k not in ('turbine_id', 'manufacturer', 'model') else v
                for k, v in row.items()
            }
    return specs


def power_output(wind_speed, air_density, spec):
    if wind_speed < spec['cut_in_speed'] or wind_speed > spec['cut_out_speed']:
        return 0.0
    area = np.pi * spec['radius'] ** 2
    raw_power = 0.5 * air_density * area * wind_speed ** 3 * spec['efficiency']
    return min(raw_power, spec['max_power'])


def generate_graph():
    specs = load_specs('TurbineSpecs.csv')
    data = defaultdict(lambda: {'wind_speed': [], 'power': []})

    with open('WeatherData.csv', 'r') as f:
        for row in csv.DictReader(f):
            tid = row['turbine_id']
            ws = float(row['wind_speed'])
            rho = float(row['air_density'])
            data[tid]['wind_speed'].append(ws)
            data[tid]['power'].append(power_output(ws, rho, specs[tid]))

    turbine_ids = sorted(data.keys())

    plt.style.use('seaborn-v0_8-whitegrid')
    fig, ax = plt.subplots(figsize=(10, 5.5))
    colors = plt.cm.tab10.colors

    for i, tid in enumerate(turbine_ids):
        ws = np.array(data[tid]['wind_speed'])
        pw = np.array(data[tid]['power'])
        spec = specs[tid]

        if len(ws) == 0:
            continue

        bins = np.linspace(0, 30, 21)
        bin_idx = np.digitize(ws, bins)
        bin_centers, bin_means = [], []
        for b in range(1, len(bins)):
            mask = bin_idx == b
            if mask.sum() > 0:
                bin_centers.append((bins[b - 1] + bins[b]) / 2)
                bin_means.append(pw[mask].mean())

        if bin_centers:
            ax.plot(bin_centers, bin_means, label=tid, color=colors[i % len(colors)], linewidth=2.2)

    ax.set_title('Wind Turbine Performance', fontsize=14)
    ax.set_xlabel('Wind Speed (m/s)', fontsize=11)
    ax.set_ylabel('Power Output (W)', fontsize=11)
    ax.set_xlim(0, 30)
    ax.set_ylim(0, max(spec['max_power'] for spec in specs.values()) * 1.05)
    ax.set_xticks(np.arange(0, 31, 5))
    ax.grid(True, alpha=0.35)
    ax.set_axisbelow(True)
    ax.legend(title='Turbine', frameon=False)
    for spine in ax.spines.values():
        spine.set_alpha(0.4)

    plt.tight_layout()
    plt.savefig('power_curves.png', dpi=200, bbox_inches='tight')
    print('saved')


if __name__ == '__main__':
    generate_graph()