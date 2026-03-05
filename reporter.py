import json

def print_audit(rows, as_json=False):
    if as_json:
        print(json.dumps(rows, indent=2)); return
    print('name                 scope  weight  impact')
    print('-' * 50)
    for r in rows:
        print(f"{r['name'][:20]:20} {r['scope'][:5]:5} {str(r['weight'])[:6]:6} {str(r['impact'])[:6]:6}")

def print_duplicates(items):
    if not items:
        print('No duplicate deps across prod/dev.'); return
    print('Duplicate dependencies:')
    for i in items:
        print(f"- {i}")

def print_suggestions(items):
    if not items:
        print('No targeted suggestions found.'); return
    print('Suggestions:')
    for i in items:
        print(f"- {i['name']}: {i['suggestion']}")
