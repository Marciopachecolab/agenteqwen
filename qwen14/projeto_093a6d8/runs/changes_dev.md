# Changes compared with the jury's changes (dev)

Method: see src/change_metric.py.

| config | runs | jury steps found (whole form) | model steps right (whole form) | **changes found** | **changes right** |
|---|---|---|---|---|---|
| gpt5-v4 | 3 | 0.01 | 0.01 | 0.27 (0.25–0.29) | 0.44 (0.42–0.45) |
| qwen27b | 3 | 0.00 | 0.00 | 0.15 (0.15–0.15) | 0.18 (0.17–0.18) |
| qwen8b | 3 | 0.00 | 0.00 | 0.08 (0.08–0.09) | 0.19 (0.17–0.21) |
| rules | 1 | 0.47 | 0.44 | 0.85 | 0.89 |
| qwen27b_ipa-conversion | 3 | 0.04 | 0.07 | 0.22 (0.20–0.25) | 0.29 (0.28–0.32) |
| qwen8b_ipa-conversion | 3 | 0.01 | 0.03 | 0.14 (0.11–0.16) | 0.35 (0.29–0.38) |
| gpt5_agent-latin | 3 | 0.02 | 0.02 | 0.27 (0.23–0.30) | 0.44 (0.39–0.49) |
| qwen14b_agent-latin | 3 | 0.02 | 0.09 | 0.18 (0.18–0.19) | 0.39 (0.37–0.41) |
| qwen8b_agent-latin | 3 | 0.01 | 0.04 | 0.17 (0.16–0.19) | 0.40 (0.38–0.44) |
| gpt5_agent-period | 3 | 0.25 | 0.24 | 0.65 (0.58–0.69) | 0.69 (0.64–0.73) |
| qwen14b_agent-period | 3 | 0.02 | 0.09 | 0.16 (0.11–0.21) | 0.33 (0.25–0.43) |
| qwen8b_agent-period | 3 | 0.02 | 0.06 | 0.17 (0.13–0.22) | 0.40 (0.30–0.46) |
| gpt5_agent-period-ex | 3 | 0.35 | 0.32 | 0.71 (0.68–0.75) | 0.76 (0.73–0.81) |
| qwen14b_agent-latin-rules-ex | 3 | 0.01 | 0.02 | 0.17 (0.12–0.21) | 0.35 (0.26–0.42) |
| qwen8b_agent-period-ex | 2 | 0.02 | 0.08 | 0.16 (0.14–0.18) | 0.38 (0.27–0.49) |
| qwen14b_agent-period-write | 1 | 0.01 | 0.04 | 0.13 | 0.30 |
| qwen8b_agent-period-write | 1 | 0.01 | 0.02 | 0.20 | 0.29 |
| qwen8b_workflow-centuries | 1 | 0.01 | 0.02 | 0.19 | 0.53 |
