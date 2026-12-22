#!/usr/bin/env python3
"""Gift tag entry: reading glasses found in the freezer."""
import os

ENTRY = (
    'To Grandma: your reading glasses, '
    'found in the freezer. '
    'The peas have been reading the labels. '
    'They know everything.'
)


def main():
    output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, 'entry.txt')
    with open(path, 'w', encoding='utf-8', newline='') as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == '__main__':
    main()
