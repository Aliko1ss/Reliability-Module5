import time
import urllib.request
import urllib.error
import math

URL = "http://127.0.0.1:8000/health"
REQUESTS = 50
MAX_ERROR_RATE = 1.0
MAX_P95 = 500.0

times = []
errors = 0

print("Starting reliability test...")
print(f"Total requests: {REQUESTS}")

for i in range(REQUESTS):
    start = time.perf_counter()

    try:
        request = urllib.request.Request(URL, method="GET")

        with urllib.request.urlopen(request, timeout=3) as response:
            if response.status != 200:
                errors += 1
            else:
                times.append((time.perf_counter() - start) * 1000)

    except Exception as error:
        errors += 1
        print(f"Request {i + 1} failed: {error}")

    time.sleep(0.02)

error_rate = errors / REQUESTS * 100

if times:
    sorted_times = sorted(times)
    index = math.ceil(0.95 * len(sorted_times)) - 1
    p95 = sorted_times[index]
else:
    p95 = float("inf")

print("\nReliability test results:")
print(f"Total requests: {REQUESTS}")
print(f"Successful requests: {len(times)}")
print(f"Failed requests: {errors}")
print(f"Error rate: {error_rate:.2f}%")
print(f"Response time p95: {p95:.2f} ms")

if error_rate > MAX_ERROR_RATE:
    raise SystemExit("FAILED: error rate exceeds the limit")

if p95 > MAX_P95:
    raise SystemExit("FAILED: p95 response time exceeds 500 ms")

print("\nPASSED: reliability requirements satisfied")
