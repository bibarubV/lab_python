#!/usr/bin/env python3

import csv
from pathlib import Path

import matplotlib.pyplot as plt
import numpy
from scipy.integrate import quad
from scipy.interpolate import CubicSpline
from scipy.optimize import minimize_scalar, root_scalar

def clock(hour):
    h, rest = divmod(round(hour*3600), 3600)
    m, s = divmod(rest, 60)
    return f"{h:02d}:{m:02d}:{s:02d}"

folder = Path(__file__).resolve().parent
limit = 22
hours = numpy.array([0, 2, 4, 6, 8, 9, 11, 13, 16, 18, 19, 21, 24])
values = numpy.array([18.4, 17.3, 16.5, 16.8, 19.1, 21.0, 24.7,
                   26.9, 26.3, 23.8, 22.4, 20.1, 18.6])

def main():
    temperature = CubicSpline(hours, values, bc_type="natural")
    with (folder / "hourly.csv").open("w", encoding="utf-8-sig", newline="") as file:
        table = csv.writer(file, delimiter=";")
        table.writerow(["Время", "Температура, °C", "Источник"])
        for hour in range(24):
            source = "замер" if hour in hours else "интерполяция"
            value = f"{temperature(hour):.2f}"
            print(f"{hour:02d}:00  {value} °C  {source}")
            table.writerow([f"{hour:02d}:00", value.replace(".", ","), source])

    low = minimize_scalar(temperature, bounds=(0, 9), method="bounded").x
    high = minimize_scalar(lambda t: -temperature(t), bounds=(9, 24), method="bounded").x
    print(f"\nМинимум: {temperature(low):.2f} °C в {clock(low)}")
    print(f"Максимум: {temperature(high):.2f} °C в {clock(high)}")

    area, error = quad(temperature, 0, 24, points=hours[1:-1])
    print(f"Средняя температура: {area/24:.2f} °C")

    def deviation(t):
        return temperature(t)-limit

    crossings = []
    for left, right in [(0, low), (low, high), (high, 24)]:
        if deviation(left)*deviation(right) < 0:
            root = root_scalar(deviation, bracket=(left, right), method="brentq").root
            crossings.append(root)
            print(f"Пересечение {limit} °C: {clock(root)}")

    t = numpy.linspace(0, 24, 1441)
    fig, ax = plt.subplots(figsize=(11, 6), layout="constrained")
    ax.plot(t, temperature(t), color="#17698b", lw=2.5, label="Кубический сплайн")
    ax.scatter(hours, values, color="#163449", edgecolor="white", s=55,
            zorder=3, label="Замеры датчика")
    ax.axhline(limit, color="#248257", ls="--", label="Верхняя граница нормы (22 °C)")
    for x, name, color, offset in [(low, "Минимум", "#5045b8", -23),
                                (high, "Максимум", "#c34028", 15)]:
        ax.scatter(x, temperature(x), color=color, s=90, zorder=4)
        ax.annotate(f"{name}: {temperature(x):.2f} °C в {clock(x)}",
                    (x, temperature(x)), xytext=(0, offset), textcoords="offset points",
                    ha="center", color=color, weight="bold")
    for x in crossings:
        ax.scatter(x, limit, color="#248257", marker="D", zorder=4)
        ax.annotate(clock(x), (x, limit), xytext=(0, -21), textcoords="offset points",
                    ha="center", color="#156442", bbox=dict(fc="white", ec="none", pad=2))
    ax.set(title="Температура воздуха в теплице за сутки", xlabel="Время, ч",
        ylabel="Температура, °C", xlim=(0, 24), ylim=(15, 29), xticks=range(0, 25, 2))
    ax.grid(alpha=0.2)
    ax.legend(loc="upper left")
    fig.savefig(folder / "temperature.png", dpi=180)
    plt.show()

if __name__ == "__main__":
    main()
