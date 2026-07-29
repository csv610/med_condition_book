#!/usr/bin/env python3
"""Add specific relationship descriptions to Related Conditions items."""

import re
import os
import glob

CHAPTERS_DIR = "chapters"

chapters = {}
for fname in sorted(glob.glob(os.path.join(CHAPTERS_DIR, 'condition_*.tex'))):
    with open(fname, encoding='utf-8', errors='ignore') as f:
        content = f.read()
    m = re.search(r'\\chapter\{([^}]+)\}', content)
    if not m:
        continue
    title = m.group(1)
    key = title.lower().strip()

    def extract_section(name):
        m2 = re.search(r'\\condsection\{' + name + r'\}\s*\n(.+?)(?:\\condsection|\\clearpage)', content, re.DOTALL)
        return m2.group(1).strip().lower() if m2 else ''

    chapters[key] = {
        'title': title, 'fname': fname,
        'desc': extract_section('Description'),
        'symptoms': extract_section('Symptoms'),
        'causes': extract_section('Causes'),
        'treatment': extract_section('Treatment'),
        'full': content.lower(),
    }


def find_explicit(src_key, tgt_key):
    src = chapters[src_key]
    tgt = chapters[tgt_key]
    b = tgt['title']
    variants = [b.lower(), b.lower().replace("'", ""), b.lower().replace("'s", "")]

    for sname, stext in [('Causes', src['causes']), ('Desc', src['desc']),
                          ('Symptoms', src['symptoms']), ('Treat', src['treatment'])]:
        for var in variants:
            pats = [
                rf'(can\s+(?:cause|lead to|result in|trigger|worsen).{{0,80}}{re.escape(var)})',
                rf'({re.escape(var)}.{{0,80}}(?:is a|include|associated with|complication|risk for))',
                rf'(increases?\s+(?:risk|chance).{{0,60}}{re.escape(var)})',
                rf'(common.{{0,30}}(?:complication|cause|finding).{{0,30}}{re.escape(var)})',
            ]
            for pat in pats:
                m = re.search(pat, stext)
                if m:
                    r = m.group(1).strip()
                    r = re.sub(r'\\[a-z]+(?:\{[^}]*\})?', '', r)
                    r = r.replace('{', '').replace('}', '').replace('  ', ' ').strip()
                    if 15 < len(r) < 200:
                        return r[0].upper() + r[1:]
    return None


def gen_rel(src_key, tgt_key):
    src = chapters[src_key]
    tgt = chapters[tgt_key]
    a, b = src['title'], tgt['title']

    e = find_explicit(src_key, tgt_key)
    if e:
        return e
    er = find_explicit(tgt_key, src_key)
    if er:
        return f'Related: {b} may involve {er[:100].lower()}'

    reasons = []
    for attr, label in [('autoimmune', 'autoimmune'), ('genetic', 'genetic'),
                         ('inflammatory', 'inflammatory')]:
        if attr in src['causes'] and attr in tgt['causes']:
            reasons.append(label)
    if 'infection' in src['causes'] and 'infection' in tgt['causes']:
        reasons.append('infection-related')

    if reasons:
        return f'Both involve {" and ".join(reasons)} mechanisms'

    shared_drugs = []
    for d in ['corticosteroids', 'steroids', 'immunosuppressants', 'antibiotics']:
        if d in src['treatment'] and d in tgt['treatment']:
            shared_drugs.append(d)
    if shared_drugs:
        return f'May be treated with {", ".join(shared_drugs)}'

    systems = {'pulmonary': 'lung', 'cardiac': 'heart', 'hepatic': 'liver',
               'renal': 'kidney', 'neurologic': 'neurologic', 'cutaneous': 'skin'}
    shared_sys = [sys_name for sys_word, sys_name in systems.items()
                  if sys_word in src.get('desc', '') and sys_word in tgt.get('desc', '')]
    if shared_sys:
        return f'Related through shared {" and ".join(shared_sys)} involvement'

    return None


def update_file(fname):
    with open(fname, encoding='utf-8', errors='ignore') as f:
        content = f.read()

    m = re.search(r'\\chapter\{([^}]+)\}', content)
    if not m:
        return content
    src_key = m.group(1).lower().strip()
    if src_key not in chapters:
        return content

    def replacer(match):
        header = match.group(1)
        body = match.group(2)
        ender = match.group(3)

        items = re.findall(r'\\item\s+(.+?)(?:\s*$)', body, re.MULTILINE)
        if not items:
            return match.group(0)

        new_items = []
        for item in items:
            ci = item.strip().rstrip('.')
            ci = re.sub(r'^And\s+', '', ci).strip()
            ci_clean = ci.split(':')[0].strip()

            target_key = None
            for key in chapters:
                if chapters[key]['title'] == ci_clean:
                    target_key = key
                    break

            if target_key and target_key != src_key:
                desc = gen_rel(src_key, target_key)
                if desc:
                    new_items.append(f'  \\item {chapters[target_key]["title"]}: {desc}')
                else:
                    new_items.append(f'  \\item {chapters[target_key]["title"]}')
            else:
                new_items.append(f'  \\item {ci_clean}')

        if new_items:
            return header + '\\begin{itemize}\n' + '\n'.join(new_items) + '\n' + ender
        return match.group(0)

    pattern = r'(\\condsection\{Related Conditions\}[^\n]*\n)(.*?)(\\end\{itemize\})'
    return re.sub(pattern, replacer, content, flags=re.DOTALL)


stats = {'updated': 0, 'with_desc': 0, 'total': 0}
for fname in sorted(glob.glob(os.path.join(CHAPTERS_DIR, 'condition_*.tex'))):
    orig = open(fname, encoding='utf-8', errors='ignore').read()
    new = update_file(fname)
    if new != orig:
        with open(fname, 'w', encoding='utf-8') as f:
            f.write(new)
        stats['updated'] += 1

for fname in sorted(glob.glob(os.path.join(CHAPTERS_DIR, 'condition_*.tex'))):
    with open(fname, encoding='utf-8', errors='ignore') as f:
        content = f.read()
    pattern = r'\\condsection\{Related Conditions\}[^\n]*\n\\begin\{itemize\}\n(.*?)\\end\{itemize\}'
    m = re.search(pattern, content, re.DOTALL)
    if m:
        items = re.findall(r'\\item (.+)', m.group(1))
        for item in items:
            stats['total'] += 1
            if ': ' in item and len(item.split(': ', 1)[1]) > 5:
                stats['with_desc'] += 1

print(f"Updated: {stats['updated']}")
print(f"Items: {stats['total']}, with descriptions: {stats['with_desc']} ({100*stats['with_desc']//max(stats['total'],1)}%)")

samples = sorted(glob.glob(os.path.join(CHAPTERS_DIR, 'condition_*.tex')))[:10]
for fname in samples:
    with open(fname, encoding='utf-8', errors='ignore') as f:
        content = f.read()
    m = re.search(r'\\chapter\{([^}]+)\}', content)
    name = m.group(1) if m else fname
    print(f"\n=== {name} ===")
    pattern = r'\\condsection\{Related Conditions\}[^\n]*\n\\begin\{itemize\}\n(.*?)\\end\{itemize\}'
    mm = re.search(pattern, content, re.DOTALL)
    if mm:
        items = re.findall(r'\\item (.+)', mm.group(1))
        for item in items[:6]:
            print(f"  {item[:130]}")
