from __future__ import annotations

import argparse
from pathlib import Path
from changeorder.core import generate_change_order


def main() -> None:
    parser = argparse.ArgumentParser(description='Create a safe, review-ready change-order draft.')
    parser.add_argument('--scope', required=True, help='Path to the original scope text')
    parser.add_argument('--request', required=True, help='Path to the customer request text')
    parser.add_argument('--client', default='')
    parser.add_argument('--project', default='')
    parser.add_argument('--trade', default='')
    args = parser.parse_args()
    draft = generate_change_order(
        Path(args.scope).read_text(encoding='utf-8'),
        Path(args.request).read_text(encoding='utf-8'),
        client_name=args.client,
        project_name=args.project,
        trade=args.trade,
    )
    print(draft.render_markdown())


if __name__ == '__main__':
    main()
