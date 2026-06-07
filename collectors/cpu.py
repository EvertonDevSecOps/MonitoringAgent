import psutil
from metrics import (
    cpu_percent_metric,
    cpu_freq_metric,
  
)

def collect_cpu():
    cpu_percent_metric.set(
        psutil.cpu_percent(interval=1)
    )

    cpu_freq_metric.set(
        psutil.cpu_freq().current
    )