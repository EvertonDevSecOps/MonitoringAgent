
import time
from prometheus_client import start_http_server
from collectors import (cpu, mem, disk, network)


def metric():
    cpu.collect_cpu()
    mem.mem_collector()
    disk.disk_collectors()
    network.network_coolector()




def main():
    start_http_server(8000)
    print("Server started on port 8000...")

    while True:
        metric()
        time.sleep(60)

if __name__ == "__main__":
    main()
