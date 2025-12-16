from prometheus_client import Counter, Histogram

REQUESTS = Counter(
    "turnover_api_requests_total",
    "Total API requests",
    ["endpoint", "status"]
)

LATENCY = Histogram(
    "turnover_api_latency_seconds",
    "API latency",
    ["endpoint"]
)
