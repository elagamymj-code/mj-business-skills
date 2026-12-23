#!/usr/bin/env python3
"""Validate portable skill structure, local links and public-edition contents."""
import re
import sys
from pathlib import Path
from urllib.parse import unquote
import yaml

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = {'mj-competitive-advantage', 'mj-financial-intelligence', 'mj-good-strategy', 'mj-hard-thing-leadership',
            'mj-high-output-management', 'mj-influence', 'mj-lean-startup', 'mj-spin-selling'}


class UniqueLoader(yaml.SafeLoader):
    pass


def mapping(loader, node):
    pairs = loader.construct_pairs(node)
    result = {}
    for key, val in pairs:
        if key in result:
            raise ValueError(f'duplicate YAML key: {key}')
        result[key] = val
    return result


UniqueLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, mapping)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def frontmatter(path):
    data = path.read_bytes()
    require(data.startswith(b'---\n'), f'{path}: missing initial YAML fence or BOM')
    text = data.decode('utf-8')
    match = re.match(r'\A---\n(.*?)\n---\n', text, re.S)
    require(match is not None, f'{path}: missing closing YAML fence')
    meta = yaml.load(match.group(1), Loader=UniqueLoader)
    require(isinstance(meta, dict), f'{path}: YAML must be a mapping')
    require(set(meta) <= {'name', 'description', 'license', 'compatibility', 'metadata'}, f'{path}: unsupported frontmatter key')
    n = meta.get('name'); desc = meta.get('description')
    require(isinstance(n, str) and re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', n) and len(n) <= 64, f'{path}: invalid name')
    require(n == path.parent.name, f'{path}: folder/name mismatch')
    require(isinstance(desc, str) and 1 <= len(desc) <= 1024 and '\n' not in desc, f'{path}: invalid description')
    if 'compatibility' in meta:
        require(isinstance(meta['compatibility'], str) and 1 <= len(meta['compatibility']) <= 500, f'{path}: invalid compatibility')
    if 'metadata' in meta:
        require(isinstance(meta['metadata'], dict) and all(isinstance(k, str) and isinstance(v, str) for k,v in meta['metadata'].items()), f'{path}: invalid metadata')
    require(len(text.splitlines()) < 500, f'{path}: main instructions too long')
    return text


def validate_links(path, boundary):
    text = path.read_text(encoding='utf-8')
    for target in re.findall(r'(?<!!)\[[^\]\n]+\]\(([^)\n]+)\)', text):
        if re.match(r'^[a-zA-Z][a-zA-Z0-9+.-]*:', target) or target.startswith('#'):
            continue
        dest = (path.parent / unquote(target.split('#', 1)[0])).resolve()
        require(dest == boundary.resolve() or boundary.resolve() in dest.parents, f'{path}: link escapes project: {target}')
        require(dest.exists(), f'{path}: broken local link {target}')


def validate(root=ROOT):
    for path in (root/'skills').rglob('*'):
        require(not path.is_symlink(), f'{path}: symlink not permitted in a portable skill')
    folders = sorted(x for x in (root/'skills').iterdir() if x.is_dir())
    require(set(x.name for x in folders) == EXPECTED, 'unexpected or missing skill directory')
    for folder in folders:
        path = folder/'SKILL.md'
        frontmatter(path)
        require(list(folder.rglob('SKILL.md')) == [path], f'{folder}: duplicate SKILL.md')
        require((folder/'references'/'field-templates.md').is_file(), f'{folder}: missing templates')
        require((folder/'COPYRIGHT.md').is_file(), f'{folder}: missing copyright notice')
        narrative = [p.name for p in folder.rglob('source-*') if p.name != 'source-clarifications.md']
        require(not narrative, f'{folder}: source narrative files do not belong in the public edition: {narrative}')
        for p in folder.rglob('*.md'):
            validate_links(p, folder)
        print(f'PASS {folder.name}')
    for path in [root/'README.md',*sorted((root/'docs').glob('*.md'))]:
        validate_links(path,root)
    print(f'PASS {len(folders)} skills; valid YAML, relative links, templates and copyright notices')


if __name__ == '__main__':
    try:
        validate()
    except (ValueError, OSError, KeyError, TypeError, yaml.YAMLError) as exc:
        print(f'FAIL: {exc}', file=sys.stderr)
        sys.exit(1)
