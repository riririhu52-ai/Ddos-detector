from collections import defaultdict
import time

requests = defaultdict(list)

REQUEST_LIMIT = 10
TIME_WINDOW = 5

def detect_ddos(ip):
    current_time = time.time()

    requests[ip].append(current_time)

    requests[ip] = [
        t for t in requests[ip]
        if current_time - t <= TIME_WINDOW
    ]

    if len(requests[ip]) > REQUEST_LIMIT:
        print(f"[ALERT] Possible DDoS attack from IP: {ip}")
    else:
        print(f"Normal traffic from {ip}")

for i in range(15):
    detect_ddos("192.168.1.1")
    time.sleep(0.3)
