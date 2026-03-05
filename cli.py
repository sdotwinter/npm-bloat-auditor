import argparse
from pathlib import Path
from parser import parse_package_json
from analyzer import audit, duplicates, suggest
from reporter import print_audit, print_duplicates, print_suggestions

def run(argv=None):
    p = argparse.ArgumentParser(prog='npm-bloat-auditor', description='Audit frontend dependency bloat.')
    sub = p.add_subparsers(dest='cmd', required=True)

    a = sub.add_parser('audit')
    a.add_argument('--package', required=True)
    a.add_argument('--json', action='store_true')

    d = sub.add_parser('duplicates')
    d.add_argument('--package', required=True)

    s = sub.add_parser('suggest')
    s.add_argument('--package', required=True)

    args = p.parse_args(argv)
    parsed = parse_package_json(Path(args.package))
    rows = audit(parsed)

    if args.cmd == 'audit':
        print_audit(rows, as_json=args.json)
    elif args.cmd == 'duplicates':
        print_duplicates(duplicates(parsed))
    elif args.cmd == 'suggest':
        print_suggestions(suggest(rows))
    return 0
