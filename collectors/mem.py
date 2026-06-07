import psutil
from metrics import (
    memory_used_metric,
    memory_percent_metric,
    swap_used_metric
)

def mem_collector():
    vmem = psutil.virtual_memory()

    memory_used_metric.set(
        vmem.used / 1024**3
    )

    memory_percent_metric.set(
        vmem.percent
    )

    swap = psutil.swap_memory()

    swap_used_metric.set(
        swap.used / 1024**3
    )
