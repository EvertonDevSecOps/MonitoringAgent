import psutil
from metrics import (
    bytes_recv_metric,
    bytes_sent_metric
)

def network_coolector():
    net = psutil.net_io_counters()

    bytes_sent_metric.set(
        net.bytes_sent / 1024**3
    )

    bytes_recv_metric.set(
        net.bytes_recv / 1024**3
    )