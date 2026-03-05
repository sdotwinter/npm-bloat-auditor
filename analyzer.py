from weight_model import estimate_weight, impact_score

def audit(parsed):
    rows = []
    for k in parsed['dependencies']:
        w = estimate_weight(k)
        rows.append({'name': k, 'scope': 'prod', 'weight': w, 'impact': impact_score(w, False)})
    for k in parsed['devDependencies']:
        w = estimate_weight(k)
        rows.append({'name': k, 'scope': 'dev', 'weight': w, 'impact': impact_score(w, True)})
    rows.sort(key=lambda x: x['impact'], reverse=True)
    return rows

def duplicates(parsed):
    d = set(parsed['dependencies'].keys())
    dev = set(parsed['devDependencies'].keys())
    return sorted(list(d & dev))

SUGGESTIONS = {
    'moment': 'Consider dayjs/date-fns for lighter date handling.',
    'lodash': 'Use lodash-es or native methods for tree-shaking wins.',
    'webpack': 'If feasible, evaluate Vite for faster dev startup.',
}

def suggest(rows):
    out = []
    for r in rows:
        if r['name'] in SUGGESTIONS:
            out.append({'name': r['name'], 'suggestion': SUGGESTIONS[r['name']]})
    return out
