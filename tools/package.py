#!/usr/bin/env python3
"""Build one portable ZIP per validated skill; no network or deployment."""
import argparse
from pathlib import Path
import zipfile
from validate import ROOT, validate


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=ROOT/'dist')
    args = parser.parse_args()
    validate()
    args.output.mkdir(parents=True, exist_ok=True)
    for skill in sorted((ROOT/'skills').iterdir()):
        if not skill.is_dir():
            continue
        out = args.output/f'{skill.name}.zip'
        with zipfile.ZipFile(out,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
            for p in sorted(skill.rglob('*')):
                if p.is_file() and not any(part in ('__pycache__','.DS_Store') or part.endswith('.pyc') for part in p.parts):
                    z.write(p,p.relative_to(skill.parent).as_posix())
        with zipfile.ZipFile(out) as z:
            names=z.namelist()
            if z.testzip() is not None or names.count(f'{skill.name}/SKILL.md') != 1 or any(not n.startswith(skill.name+'/') for n in names):
                raise ValueError(f'Invalid ZIP: {out}')
        print(f'PACKAGED {out.name}')

if __name__ == '__main__':
    main()
