# ttl-quota-cache

A cache implementation with TTL (time-to-live) and LRU (least-recently-used) eviction.

## Setup

Requires Python 3.11+

```bash
pip install -r requirements.txt
```

## Running Tests

```bash
pytest -q
```

## Running Specific Test Files

```bash
pytest tests/test_phase1_ttl.py -v
pytest tests/test_phase1_lru.py -v
pytest tests/test_phase1_edge_cases.py -v
```
