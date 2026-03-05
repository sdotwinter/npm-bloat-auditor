import json
from pathlib import Path

def parse_package_json(path: Path):
    data = json.loads(path.read_text(encoding='utf-8'))
    deps = data.get('dependencies', {}) or {}
    dev = data.get('devDependencies', {}) or {}
    return {'dependencies': deps, 'devDependencies': dev}
