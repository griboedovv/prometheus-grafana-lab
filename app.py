import random
import time

from prometheus_client import (
    Counter,
    Gauge,
    Histogram,
    start_http_server,
)


EVENTS_TOTAL = Counter(
    "lab_events_total",
    "Общее количество сгенерированных событий",
)

TEMPERATURE = Gauge(
    "lab_temperature_celsius",
    "Смоделированная температура в градусах Цельсия",
)

LOAD_PERCENT = Gauge(
    "lab_load_percent",
    "Смоделированная загрузка в процентах",
)

OPERATION_DURATION = Histogram(
    "lab_operation_duration_seconds",
    "Продолжительность выполнения смоделированной операции",
    buckets=(0.01, 0.025, 0.05, 0.1, 0.2, 0.3, 0.5),
)


def main():
    start_http_server(8000)

    temperature = 23.5

    while True:
        operation_started = time.monotonic()

        time.sleep(random.uniform(0.02, 0.45))

        operation_duration = time.monotonic() - operation_started

        OPERATION_DURATION.observe(operation_duration)
        EVENTS_TOTAL.inc()

        temperature += random.uniform(-0.8, 0.8)
        temperature = max(19.0, min(29.0, temperature))

        TEMPERATURE.set(temperature)
        LOAD_PERCENT.set(random.uniform(10.0, 90.0))

        time.sleep(1)


if __name__ == "__main__":
    main()
