"""Read-only source analysis; generated response material stays in work/."""
from pathlib import Path
import collections
import datetime as dt
import hashlib
import json
import re
import statistics as st

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
LOG = Path(r'C:\Users\marci\Downloads\CORRIDATESTESQWEN14E8LIGADOEDESLIDADOV22_ULTIMA CORRIDA.txt')
text = LOG.read_text(encoding='utf-8-sig')
names = list(dict.fromkeys(Path(s.strip()).name for s in re.findall(r'^Resultados:\s*(.+)$', text, re.M)))


def load_run(directory):
    path = next(directory.rglob('dev_all_evaluation.json'))
    evaluation = json.loads(path.read_text(encoding='utf-8'))
    config = json.loads((directory / 'config.json').read_text(encoding='utf-8'))
    status = json.loads((path.parent / 'status.json').read_text(encoding='utf-8'))
    attempts = [json.loads(s) for s in (path.parent / 'dev_attempts.jsonl').read_text(encoding='utf-8').splitlines()]
    events = [json.loads(s) for s in (path.parent / 'api_calls.jsonl').read_text(encoding='utf-8').splitlines()]
    times = [(dt.datetime.fromisoformat(e['timestamp']), e.get('duration_seconds', 0)) for e in events]
    return {'id': directory.name, 'path': str(path), 'model': '14B' if '14b' in directory.name else '8B',
            'thinking': 'ligado' if config['extra']['chat_template_kwargs']['enable_thinking'] else 'desligado',
            'nwords': evaluation['summary']['entries_total'], 'summary': evaluation['summary'],
            'seconds': status['duration_seconds'], 'calls': status['api_calls'],
            'turns': status.get('model_turns_all_attempts'), 'config': config,
            'counters': status.get('counters_all_attempts'), 'review': status.get('historical_review_required'),
            'api_start': min(t for t, _ in times).isoformat(),
            'api_end': max(t + dt.timedelta(seconds=d) for t, d in times).isoformat(),
            'http_errors': [e['error'] for e in events if e['event'] == 'error'],
            'words': [{'id': e['id'], 'word': e['word'], 'recall': e['transformations']['exact_recall'],
                       'weighted_recall': e['transformations']['recall'], 'final': e['transformations']['final_form'],
                       'latin_ok': not e['etymon']['tags'], 'latin_tags': e['etymon']['tags']}
                      for e in evaluation['entries']],
            'choices': [{'id': e['id'], 'latin': (e.get('prediction') or {}).get('latin_form'),
                         'final': (e.get('prediction') or {}).get('final_form'),
                         'decisions': e.get('historical_decisions', [])} for e in attempts]}


runs = [load_run(ROOT / 'V22Fireworks/execucoes' / name) for name in names]
assert len(runs) == 12
assert all(r['summary']['entries_scored'] == r['nwords'] for r in runs)
assert len({r['config']['engine_provenance']['controller_sha256'] for r in runs}) == 1
assert len({r['config']['engine_provenance']['historical_policy_sha256'] for r in runs}) == 1
groups = collections.defaultdict(list)
for run in runs:
    groups[(run['nwords'], run['model'], run['thinking'])].append(run)


def aggregate(items, label, **extra):
    vals = [x['summary']['exact_recall'] for x in items]
    return {'label': label, 'n': len(items), 'min': min(vals) * 100,
            'mean': st.mean(vals) * 100, 'max': max(vals) * 100,
            'values': [v * 100 for v in vals],
            'final_mean': st.mean(x['summary']['final_form_correct'] / x['summary']['entries_total'] for x in items) * 100,
            'final_total': sum(x['summary']['final_form_correct'] for x in items),
            'requested_total': sum(x['summary']['entries_total'] for x in items),
            'precision_mean': st.mean(x['summary']['exact_precision'] for x in items) * 100,
            'weighted_recall_mean': st.mean(x['summary']['recall'] for x in items) * 100,
            'time_mean': st.mean(x.get('seconds', 0) for x in items),
            'paths': [x.get('path') for x in items], **extra}


stats = []
for (nwords, model, thinking), items in sorted(groups.items()):
    stats.append(aggregate(items, f'{model} · {thinking}', model=model, thinking=thinking, nwords=nwords))

heat = []
for row in stats:
    if row['nwords'] != 8:
        continue
    items = groups[(8, row['model'], row['thinking'])]
    for word in items[0]['words']:
        observations = [next(w for w in item['words'] if w['id'] == word['id']) for item in items]
        heat.append({'config': row['label'], 'word': word['word'].split(' > ')[0],
                     'recall': st.mean(w['recall'] for w in observations) * 100,
                     'final': st.mean(w['final'] for w in observations) * 100})

remote = json.loads((OUT / 'remote-summaries.json').read_text(encoding='utf-8'))
history = []
for loop in (5, 6):
    for model, stem in [('8B', 'qwen8b_'), ('GPT-5', 'gpt5_')]:
        items = [r for r in remote if f'/loop{loop}/' in r['path'] and stem in r['path']]
        if items:
            history.append(aggregate(items, f'Loop{loop} · {model}', model=model, stage=f'Loop{loop}',
                                     thinking='nao registrado', nwords=8))

for folder, stage in [('fireworks', 'FW Loop6'), ('V2fireworks', 'V2'), ('V21Fireworks', 'V2.1')]:
    stage_groups = collections.defaultdict(list)
    for path in sorted((ROOT / folder / 'execucoes').rglob('*evaluation.json')):
        if 'completed' in path.name:
            continue
        evaluation = json.loads(path.read_text(encoding='utf-8'))
        summary = evaluation.get('summary', {})
        if summary.get('entries_total') != 8 or summary.get('entries_scored') != 8:
            continue
        run_dir = next((p for p in path.parents if p.parent.name == 'execucoes'), None)
        if run_dir is None:
            continue
        config = run_dir.name
        model = '14B' if '14b' in config else '8B'
        thinking = 'desligado' if 'thinking_desligado' in config else 'ligado'
        stage_groups[(model, thinking)].append({'summary': summary, 'path': str(path)})
    for (model, thinking), items in sorted(stage_groups.items()):
        history.append(aggregate(items, f'{stage} · {model} · {thinking}', model=model, stage=stage,
                                 thinking=thinking, nwords=8))
for row in stats:
    if row['nwords'] == 8:
        history.append({**row, 'stage': 'V2.2', 'label': f'V2.2 · {row["label"]}'})

overlaps = []
for i, a in enumerate(runs):
    for b in runs[i + 1:]:
        if a['model'] == b['model']:
            lo = max(dt.datetime.fromisoformat(a['api_start']), dt.datetime.fromisoformat(b['api_start']))
            hi = min(dt.datetime.fromisoformat(a['api_end']), dt.datetime.fromisoformat(b['api_end']))
            if lo < hi:
                overlaps.append({'a': a['id'], 'b': b['id'], 'seconds': (hi - lo).total_seconds()})

result = {'metric': 'Macro recall exato das etapas, media por palavra; intervalo observado entre corridas, nao IC.',
          'stats': stats, 'heat': heat, 'history': history, 'runs': runs, 'overlaps': overlaps,
          'excluded': ['Piloto 14B 012711: incompleto e ausente do arquivo enviado.',
                       'Relatorios completed duplicados das mesmas corridas.',
                       'Historico interrompido com menos de oito previsoes excluido do grafico historico.'],
          'shared_dataset_sha256': hashlib.sha256((ROOT / 'data/dataset/phonetics/dev.json').read_bytes()).hexdigest(),
          'shared_evaluator_sha256': hashlib.sha256((ROOT / 'src/evaluation.py').read_bytes()).hexdigest()}
(OUT / 'analise.json').write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding='utf-8')
print(json.dumps({'stats': stats, 'history': [{k: h[k] for k in ('label', 'n', 'min', 'mean', 'max')} for h in history],
                  'overlaps': overlaps}, ensure_ascii=False, indent=1))
