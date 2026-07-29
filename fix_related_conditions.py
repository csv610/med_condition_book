#!/usr/bin/env python3
"""Sort Related Conditions sections and flag non-chapter entries."""

import re
import os
import glob

CHAPTERS_DIR = "chapters"

# Build canonical chapter titles
title_map = {}
for fname in sorted(glob.glob(os.path.join(CHAPTERS_DIR, 'condition_*.tex'))):
    with open(fname, encoding='utf-8', errors='ignore') as f:
        content = f.read()
    m = re.search(r'\\chapter\{([^}]+)\}', content)
    if m:
        title = m.group(1)
        key = title.lower().strip()
        title_map[key] = title

def find_chapter(item):
    """Try to match item to a chapter title."""
    t = item.lower().strip().rstrip('.')
    t = re.sub(r'^and\s+', '', t)
    
    # Direct match
    if t in title_map:
        return title_map[t]
    
    # Check contains/substring
    for key, title in title_map.items():
        if t == key or t in key or key in t:
            return title
    
    return None

stats = {'changed': 0, 'items_sorted': 0, 'items_flagged': [], 'no_section': 0}

for fname in sorted(glob.glob(os.path.join(CHAPTERS_DIR, 'condition_*.tex'))):
    with open(fname, encoding='utf-8', errors='ignore') as f:
        content = f.read()
    
    m = re.search(r'\\chapter\{([^}]+)\}', content)
    chapter_name = m.group(1) if m else fname
    
    # Find Related Conditions section with itemize
    pattern = r'(\\condsection\{Related Conditions\}[^\n]*\n)(.*?)(\\end\{itemize\})'
    
    def replacer(match):
        header = match.group(1)
        body = match.group(2)
        ender = match.group(3)
        
        items = re.findall(r'\\item\s+(.+?)(?:\s*$)', body, re.MULTILINE)
        if not items:
            return match.group(0)
        
        cleaned = []
        flags = []
        for item in items:
            ci = item.strip().rstrip('.')
            ci = re.sub(r'^And\s+', '', ci)
            matched = find_chapter(ci)
            if matched and matched.lower() != chapter_name.lower():
                cleaned.append(matched)
            else:
                flags.append(ci)
        
        cleaned.sort(key=lambda x: x.lower())
        
        if flags:
            stats['items_flagged'].append((chapter_name, flags))
        
        if cleaned:
            new_body = '\n'.join('  \\item ' + c for c in cleaned) + '\n'
            stats['changed'] += 1
            stats['items_sorted'] += len(cleaned)
            return header + '\\begin{itemize}\n' + new_body + ender
        return match.group(0)
    
    new_content = re.sub(pattern, replacer, content, flags=re.DOTALL)
    
    if new_content != content:
        with open(fname, 'w', encoding='utf-8') as f:
            f.write(new_content)

print(f"Files changed: {stats['changed']}")
print(f"Items sorted: {stats['items_sorted']}")
print(f"Chapters with flagged items: {len(stats['items_flagged'])}")

# Summary of flagged items
flag_counts = {}
for chapter, items in stats['items_flagged']:
    for item in items:
        flag_counts[item] = flag_counts.get(item, 0) + 1

print(f"\nMost common flagged items (not matching any chapter):")
for item, count in sorted(flag_counts.items(), key=lambda x: -x[1])[:30]:
    print(f"  {item} ({count}x)")
