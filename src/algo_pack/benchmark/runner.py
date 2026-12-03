import time
import csv
import math
import statistics

from algo_pack.algorithms.sorting import bubble_sort, merge_sort
from algo_pack.generators.datasets import gen_random, gen_sorted, gen_reverse, gen_almost_sorted, gen_with_dublicates
from algo_pack.constant import  EXPECTED, FIELDS, ALGORITHMS, GENERATORS




def measure_func(func, data, repeat=5):
    """Измеряет время работы функции несколько раз."""

    if not callable(func):
        raise TypeError("Нужно передать функцию")

    if type(repeat) is not int:
        raise TypeError("Количество повторов должно быть целым числом")

    if repeat <= 0:
        raise ValueError("Количество повторов должно быть больше нуля")

    times = []

    for _ in range(repeat):
        data_copy = list(data)

        start = time.perf_counter()
        func(data_copy)
        end = time.perf_counter()

        times.append(end - start)

    return times


def run_benchmark():
    """Запускает тестирование алгоритмов на разных наборах данных."""

    sizes = [100, 1_000, 10_000]
    repeats = 5
    seed = 67

    results = []

    for size in sizes:
        for data_name, generator in GENERATORS.items():

            data = generator(size, seed=seed)

            for algo_name, sorting_func in ALGORITHMS.items():

                times = measure_func(
                    sorting_func,
                    data,
                    repeat=repeats
                )

                results.append({
                    "Алгоритм": algo_name,
                    "Тип данных": data_name,
                    "Размер": size,
                    "Повторы": repeats,
                    "Среднее (мс)": round(statistics.mean(times) * 1000, 5),
                    "Медиана (мс)": round(statistics.median(times) * 1000, 5),
                    "Мин (мс)": round(min(times) * 1000, 5),
                })

    return results

"""
def growth_section(results):
    lines = [
        "\n## Анализ роста времени работы\n",
        "| Алгоритм | Размеры | Рост времени | Ожидаемый рост |",
        "|---|---|---|---|",
    ]

    for algo_name in ALGORITHMS:

        rows = [
            row for row in results
            if row["Алгоритм"] == algo_name
            and row["Тип данных"] == "random"
        ]

        rows.sort(key=lambda row: row["Размер"])

        for i in range(len(rows) - 1):
            first = rows[i]
            second = rows[i + 1]

            n1 = first["Размер"]
            n2 = second["Размер"]

            if n1 <= 1 or n2 <= 1:
                continue

            t1 = first["Среднее (мс)"]
            t2 = second["Среднее (мс)"]

            if t1 == 0:
                continue

            actual_growth = t2 / t1

            if algo_name == "bubble_sort":
                expected_growth = (n2 / n1) ** 2
            else:
                expected_growth = (
                    n2 * math.log2(n2)
                ) / (
                    n1 * math.log2(n1)
                )

            lines.append(
                f"| {algo_name} | {n1} → {n2} "
                f"| {actual_growth:.2f} "
                f"| {expected_growth:.2f} |"
            )


    return lines
"""

def save_to_markdown(results, path="benchmark_report.md"):
    """Сохраняет результаты в Markdown."""

    lines = [
        "# Результаты Benchmark\n",
        "| Алгоритм | Тип данных | Размер | Повторы | Среднее (мс) | Медиана (мс) | Мин (мс) |",
        "|---|---|---:|---:|---:|---:|---:|",
    ]

    for row in results:
        lines.append(
            f"| {row['Алгоритм']} "
            f"| {row['Тип данных']} "
            f"| {row['Размер']} "
            f"| {row['Повторы']} "
            f"| {row['Среднее (мс)']} "
            f"| {row['Медиана (мс)']} "
            f"| {row['Мин (мс)']} |"
        )

    # lines.extend(growth_section(results))

    with open(path, "w", encoding="utf-8") as file:
        file.write("\n".join(lines))


def save_to_csv(results, path="benchmark_report.csv"):
    """Сохраняет результаты в CSV."""

    with open(path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(results)

def main():
    benchmark_results = run_benchmark()
    save_to_markdown(benchmark_results)
    save_to_csv(benchmark_results)
    print("Тестирование завершено")


if __name__ == "__main__":
    main()
