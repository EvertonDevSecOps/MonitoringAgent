from prometheus_client import Gauge, start_http_server

# CPU collector
cpu_percent_metric = Gauge(
    'system_cpu_ysage_percent',
    'Percentual de uso de CPU'
)

cpu_freq_metric = Gauge(
    'system_cpu_frequency_mhz',
    'Frequencia atual da CPU'
)

# Memory Collector
memory_used_metric = Gauge(
    'memory_used_metric_gb',
    'Memoria utilizada em GB'
)

memory_percent_metric = Gauge(
    'system_memory_usage_percent',
    'Percentual de memoria utilizada'
)

# Swap memory collector

swap_used_metric = Gauge(
    'system_swap_used_gb',
    'Swap utilizada em GB'
)

# disk collector
disk_usage_metric = Gauge(
    'system_disk_usage_percent',
    'Uso do disco em percentual'
)

disk_read_metrics = Gauge(
    'system_disk_read_gb',
    'Leitura acumulada em GB'
)

disk_write_metric = Gauge(
    'system_disk_write_gb',
    'Escrita acumulada em GB'
)

# Network collector
bytes_sent_metric = Gauge(
    'system_network_sent_gb',
    'Bytes enviado em GB'
)

bytes_recv_metric = Gauge(
    'system_network_recived_gb',
    'Bytes recebidos em GB'
)

    



