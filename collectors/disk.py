import psutil
from metrics import (
    disk_usage_metric,
    disk_read_metrics,
    disk_write_metric
)

def disk_collectors():
    disk = psutil.disk_usage('C:\\')

    disk_usage_metric.set(
        disk.percent
    )

    disk_io = psutil.disk_io_counters()

    disk_read_metrics.set(
        disk_io.read_bytes / 1024**3
    )

    disk_write_metric.set(
        disk_io.write_bytes / 1024**3
    )