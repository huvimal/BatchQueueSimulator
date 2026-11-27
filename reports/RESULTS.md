# BatchQueueSimulator — measured local run

Discrete-event batching simulation with declared .8+.3*batch service cost, not actual inference latency, serving throughput or measured hardware performance.

## Results

```json
{
  "single": {
    "p50_latency": 74.15253741022404,
    "p95_latency": 131.8792419935958,
    "completed": 250,
    "elapsed_simulated": 275.00000000000256,
    "batches": 250,
    "mean_batch_size": 1.0
  },
  "batch_4": {
    "p50_latency": 4.051025444504402,
    "p95_latency": 9.152137819997805,
    "completed": 250,
    "elapsed_simulated": 141.0055051895885,
    "batches": 75,
    "mean_batch_size": 3.3333333333333335
  },
  "checks": [
    "Every synthetic request completes once",
    "Batch capacity enforced"
  ],
  "scope": "Discrete-event batching simulation with declared .8+.3*batch service cost, not actual inference latency, serving throughput or measured hardware performance."
}
```

Local experiment assertions passed. This does not establish production readiness or performance on real customer data. Source fingerprints and dependency versions are in results.json.
