from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List
import numpy as np

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Embedded telemetry data
DATA = [
  {"region":"apac","service":"payments","latency_ms":161.16,"uptime_pct":99.489,"timestamp":20250301},
  {"region":"apac","service":"catalog","latency_ms":183.79,"uptime_pct":99.084,"timestamp":20250302},
  {"region":"apac","service":"support","latency_ms":103.15,"uptime_pct":98.757,"timestamp":20250303},
  {"region":"apac","service":"payments","latency_ms":187.6,"uptime_pct":98.683,"timestamp":20250304},
  {"region":"apac","service":"support","latency_ms":223.25,"uptime_pct":98.112,"timestamp":20250305},
  {"region":"apac","service":"payments","latency_ms":118.39,"uptime_pct":98.892,"timestamp":20250306},
  {"region":"apac","service":"payments","latency_ms":147.35,"uptime_pct":97.505,"timestamp":20250307},
  {"region":"apac","service":"recommendations","latency_ms":195.13,"uptime_pct":97.701,"timestamp":20250308},
  {"region":"apac","service":"catalog","latency_ms":135.72,"uptime_pct":98.833,"timestamp":20250309},
  {"region":"apac","service":"payments","latency_ms":162.9,"uptime_pct":99.478,"timestamp":20250310},
  {"region":"apac","service":"checkout","latency_ms":123.29,"uptime_pct":99.378,"timestamp":20250311},
  {"region":"apac","service":"checkout","latency_ms":166.9,"uptime_pct":97.42,"timestamp":20250312},
  {"region":"emea","service":"checkout","latency_ms":209.59,"uptime_pct":97.762,"timestamp":20250301},
  {"region":"emea","service":"catalog","latency_ms":206.63,"uptime_pct":98.24,"timestamp":20250302},
  {"region":"emea","service":"payments","latency_ms":178.48,"uptime_pct":98.993,"timestamp":20250303},
  {"region":"emea","service":"recommendations","latency_ms":188.22,"uptime_pct":98.531,"timestamp":20250304},
  {"region":"emea","service":"analytics","latency_ms":132.99,"uptime_pct":98.718,"timestamp":20250305},
  {"region":"emea","service":"analytics","latency_ms":156.4,"uptime_pct":99.48,"timestamp":20250306},
  {"region":"emea","service":"payments","latency_ms":202.63,"uptime_pct":98.325,"timestamp":20250307},
  {"region":"emea","service":"catalog","latency_ms":125.22,"uptime_pct":98.0,"timestamp":20250308},
  {"region":"emea","service":"catalog","latency_ms":155.01,"uptime_pct":99.118,"timestamp":20250309},
  {"region":"emea","service":"recommendations","latency_ms":176.64,"uptime_pct":97.729,"timestamp":20250310},
  {"region":"emea","service":"checkout","latency_ms":139.97,"uptime_pct":98.789,"timestamp":20250311},
  {"region":"emea","service":"catalog","latency_ms":158.88,"uptime_pct":98.475,"timestamp":20250312},
  {"region":"amer","service":"catalog","latency_ms":218.88,"uptime_pct":97.464,"timestamp":20250301},
  {"region":"amer","service":"catalog","latency_ms":198.13,"uptime_pct":98.619,"timestamp":20250302},
  {"region":"amer","service":"catalog","latency_ms":191.19,"uptime_pct":97.236,"timestamp":20250303},
  {"region":"amer","service":"support","latency_ms":176.52,"uptime_pct":97.258,"timestamp":20250304},
  {"region":"amer","service":"checkout","latency_ms":200.74,"uptime_pct":98.811,"timestamp":20250305},
  {"region":"amer","service":"recommendations","latency_ms":98.63,"uptime_pct":97.555,"timestamp":20250306},
  {"region":"amer","service":"analytics","latency_ms":158.81,"uptime_pct":98.494,"timestamp":20250307},
  {"region":"amer","service":"recommendations","latency_ms":216.21,"uptime_pct":97.418,"timestamp":20250308},
  {"region":"amer","service":"payments","latency_ms":131.48,"uptime_pct":97.325,"timestamp":20250309},
  {"region":"amer","service":"payments","latency_ms":198.61,"uptime_pct":98.784,"timestamp":20250310},
  {"region":"amer","service":"catalog","latency_ms":138.38,"uptime_pct":97.26,"timestamp":20250311},
  {"region":"amer","service":"recommendations","latency_ms":189.4,"uptime_pct":99.442,"timestamp":20250312},
]


class LatencyRequest(BaseModel):
    regions: List[str]
    threshold_ms: float


@app.post("/")
async def latency_metrics(req: LatencyRequest):
    result = {}
    for region in req.regions:
        records = [r for r in DATA if r["region"] == region]
        if not records:
            continue
        latencies = [r["latency_ms"] for r in records]
        uptimes = [r["uptime_pct"] for r in records]

        result[region] = {
            "avg_latency": round(float(np.mean(latencies)), 4),
            "p95_latency": round(float(np.percentile(latencies, 95)), 4),
            "avg_uptime":  round(float(np.mean(uptimes)), 4),
            "breaches":    sum(1 for l in latencies if l > req.threshold_ms),
        }
    return result
