# Simulation Log

Record of the simulation results saved in `results/` while developing and tuning the Team 9 planner.

**Saved run records: 3,705** (one record = one scenario run by one planner).

This is a lower bound. Many quick checks (single `run_simulation.py` / `tools/trace.py` runs and unsaved `tools/stress.py` sweeps) were printed to the terminal and not written to a file. Including those, the estimated total is roughly 3,000–6,000+ scenario runs.

## Saved runs by day

| Date | Saved runs |
|---|---:|
| 2026-11-17 | 2,275 |
| 2026-12-01 | 629 |
| 2026-12-02 | 801 |

## Files

| File | Saved | Runs |
|---|---|---:|
| `all_scores.json` | 2026-11-17 11:54 | 17 |
| `stress_v0.json` | 2026-11-17 14:11 | 74 |
| `stress_v1.json` | 2026-11-17 14:26 | 73 |
| `stress_v2.json` | 2026-11-17 14:32 | 73 |
| `stress_v3.json` | 2026-11-17 14:35 | 73 |
| `stress_v4.json` | 2026-11-17 14:38 | 73 |
| `stress_v5.json` | 2026-11-17 14:41 | 73 |
| `stress_v6.json` | 2026-11-17 14:43 | 73 |
| `stress_v7.json` | 2026-11-17 14:49 | 90 |
| `stress_v8.json` | 2026-11-17 14:52 | 90 |
| `t9_v1.json` | 2026-11-17 15:47 | 180 |
| `t9_v2.json` | 2026-11-17 15:53 | 180 |
| `t9_v3.json` | 2026-11-17 16:04 | 132 |
| `t9_v4.json` | 2026-11-17 16:06 | 132 |
| `t9_v5.json` | 2026-11-17 16:08 | 132 |
| `t9_v6.json` | 2026-11-17 16:10 | 132 |
| `t9_v7.json` | 2026-11-17 16:27 | 132 |
| `t9_v8.json` | 2026-11-17 16:29 | 132 |
| `t9_v9.json` | 2026-11-17 16:51 | 138 |
| `t9_v10.json` | 2026-11-17 17:30 | 138 |
| `t9_v11.json` | 2026-11-17 17:34 | 138 |
| `baseline_cache.json` | 2026-12-01 11:42 | 2 |
| `t9_v12_fix.json` | 2026-12-01 11:43 | 89 |
| `t9_exp1.json` | 2026-12-01 13:39 | 89 |
| `t9_exp2.json` | 2026-12-01 13:42 | 89 |
| `t9_exp3.json` | 2026-12-01 13:49 | 89 |
| `t9_exp4.json` | 2026-12-01 13:51 | 89 |
| `t9_exp5.json` | 2026-12-01 13:54 | 89 |
| `t9_exp6.json` | 2026-12-01 13:58 | 89 |
| `results.csv` | 2026-12-01 14:22 | 2 |
| `results.json` | 2026-12-01 14:22 | 2 |
| `t9_exp7.json` | 2026-12-02 10:03 | 89 |
| `t9_exp8.json` | 2026-12-02 10:08 | 89 |
| `t9_fa200.json` | 2026-12-02 10:10 | 89 |
| `t9_fa300.json` | 2026-12-02 10:12 | 89 |
| `t9_faall.json` | 2026-12-02 10:14 | 89 |
| `t9_cu1.json` | 2026-12-02 10:17 | 89 |
| `t9_cu2.json` | 2026-12-02 10:20 | 89 |
| `t9_cl0.99.json` | 2026-12-02 11:16 | 89 |
| `t9_cl1.0.json` | 2026-12-02 11:18 | 89 |

## File groups

- `stress_v*.json`: full `tools/stress.py` sweeps over the stress/robustness suites (baseline vs. student/team9).
- `t9_v*.json`, `t9_exp*.json`, `t9_cl*`, `t9_cu*`, `t9_fa*`: Team 9 planner tuning experiments (parameter variants).
- `baseline_cache.json`: cached baseline results used by `--baseline-cache` / `--valid-only`.
- `all_scores.json`, `results.json`, `results.csv`: `evaluate.py` outputs.
