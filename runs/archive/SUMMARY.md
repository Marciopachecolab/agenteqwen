# Archived runs: summary

All archived runs are **Qwen3-8B** and stopped after **one word only** (cantare > chanter, gold final form [šãntę́]).
Scores below are on that single word (evaluation.py, same metrics as the other runs), so they are only indicative.

| run | type | what it tested | Latin form | final form given | steps | recall | precision | steps score |
|---|---|---|---|---|---|---|---|---|
| agent_check | ReAct agent | ReAct + check_step tool to verify each step | ✓ | [šã́t] | 4 | 0.00 | 0.00 | 0.00 |
| agent_century | century workflow (thinking) | code walks century by century, model applies that century's rules | ✓ | [t̮intyę́] | 8 | **0.15** | 0.25 | **0.35** |
| agent_century_nothink | century workflow, no thinking | same, thinking off | ✓ | [kantā́r] | 1 | 0.00 | 0.00 | 0.00 |
| agent_century_nothink_v2 | century workflow, no thinking | prompt fixes | ✓ | [kantā́r] | 4 | 0.08 | 0.25 | 0.06 |
| agent_century_nothink_v3 | century workflow, no thinking | more prompt fixes | ✓ | [inkãntíi̯R] | 6 | 0.00 | 0.00 | 0.00 |
| agent_team_nothink | team (selector → reviewer → writer), no thinking | split roles | ✓ | [k̮antā́r̮] | 3 | 0.00 | 0.00 | 0.00 |
| agent_team_filter | team + rule filter, writer thinks | code filters rules by conditions first | ✓ | [t͜šãnā́ę] | 7 | 0.00 | 0.00 | 0.00 |
| agent_team_conditions | team + filter + forced condition check | reviewer must check each condition | ✓ | [kantã́] | 4 | 0.00 | 0.00 | 0.00 |

## Takeaways
- The Latin form (from the latin_form tool) is always right; the problem is the sound changes.
- No run reached the right final form. Only agent_century (with thinking) found some correct steps.
- Turning thinking off made things worse (forms stay almost unchanged: [kantā́r]).
- The team runs chained rules wrongly or stopped early; filtering rules did not fix it.
- These ideas were dropped; qwen8b_workflow-team (with plan_century) is their successor.

Each folder now also has dev_predictions.json, dev_evaluation.json and dev_report.md.
