#!/usr/bin/env python3
"""
Generate medical condition chapters from MedlinePlus.
Fetches condition list, compares with existing, creates detailed chapters for missing ones.
"""

import os
import re
import sys
import time
import string
import requests
from bs4 import BeautifulSoup
from pathlib import Path

CHAPTERS_DIR = Path(__file__).parent / "chapters"
MASTER_FILE = Path(__file__).parent / "medical_conditions.tex"

# Template matching HumanDiseases style - detailed, evidence-based
CHAPTER_TEMPLATE = r"""\chapter{%(title)s}
\label{ch:%(label)s}

%(description)s

%%-------------------------------------------------------------
\section{Symptoms}
%%-------------------------------------------------------------

%(symptoms)s

%%-------------------------------------------------------------
\section{Causes and Risk Factors}
%%-------------------------------------------------------------

%(causes)s

%%-------------------------------------------------------------
\section{Diagnosis}
%%-------------------------------------------------------------

%(diagnosis)s

%%-------------------------------------------------------------
\section{Treatment}
%%-------------------------------------------------------------

%(treatment)s

%%-------------------------------------------------------------
\section{Prevention}
%%-------------------------------------------------------------

%(prevention)s

%%-------------------------------------------------------------
\section{When to Seek Medical Attention}
%%-------------------------------------------------------------

%(when_to_seek)s

%%-------------------------------------------------------------
\section{Related Conditions}
%%-------------------------------------------------------------

%(related)s

%%-------------------------------------------------------------
\section{References}
%%-------------------------------------------------------------

\begin{enumerate}
%(references)s
\end{enumerate}

\clearpage
"""


def slugify(text):
    """Convert condition name to filename-safe slug."""
    text = text.lower()
    text = re.sub(r'[^\w\s-]', '', text)
    text = re.sub(r'[\s-]+', '_', text)
    return text.strip('_')


def fetch_medlineplus_conditions():
    """Load conditions from local deduplicated file."""
    conditions_file = Path(__file__).parent / "medline_conditions.txt"
    if conditions_file.exists():
        with open(conditions_file, 'r') as f:
            conditions = [line.strip() for line in f if line.strip()]
        print(f"Loaded {len(conditions)} conditions from local file")
        return conditions
    else:
        print("Local conditions file not found, trying to fetch from web...")
        # Fallback to web fetch
        conditions = set()
        session = requests.Session()
        session.headers.update({'User-Agent': 'Mozilla/5.0 (Medical Reference Bot)'})

        url = "https://medlineplus.gov/all_healthtopics.html"
        try:
            resp = session.get(url, timeout=30)
            resp.raise_for_status()
            soup = BeautifulSoup(resp.text, 'html.parser')

            for link in soup.find_all('a', href=True):
                href = link['href']
                text = link.get_text(strip=True)
                if ('/healthtopic/' in href or '/ency/article/' in href) and text and len(text) > 2:
                    parent_text = link.parent.get_text(strip=True) if link.parent else ''
                    if 'see' not in parent_text.lower():
                        conditions.add(text)
        except Exception as e:
            print(f"Error fetching all topics: {e}")

        return sorted(conditions)


def get_existing_conditions():
    """Get list of existing condition chapter files."""
    existing = set()
    for f in CHAPTERS_DIR.glob("condition_*.tex"):
        name = f.stem.replace("condition_", "")
        # Convert back to title case for comparison
        existing.add(name.replace("_", " ").title())
    return existing


def fetch_condition_page(condition_name):
    """Fetch the MedlinePlus page for a specific condition."""
    session = requests.Session()
    session.headers.update({'User-Agent': 'Mozilla/5.0 (Medical Reference Bot)'})

    # Try to find the URL by searching
    search_url = f"https://medlineplus.gov/search.html?query={requests.utils.quote(condition_name)}"
    try:
        resp = session.get(search_url, timeout=30)
        soup = BeautifulSoup(resp.text, 'html.parser')

        # Find first result link to health topic
        for link in soup.find_all('a', href=True):
            href = link['href']
            if '/healthtopic/' in href or '/ency/article/' in href:
                full_url = href if href.startswith('http') else f"https://medlineplus.gov{href}"
                content = fetch_page_content(full_url, session)
                if content and any(content.values()):
                    return content
    except Exception as e:
        print(f"  Search error for {condition_name}: {e}")

    # Fallback: try common URL patterns for MedlinePlus health topics
    slug = slugify(condition_name)
    # MedlinePlus uses various URL patterns - try the most common ones
    patterns = [
        f"https://medlineplus.gov/{slug}.html",
        f"https://medlineplus.gov/{slug.lower().replace('_', '')}.html",
        f"https://medlineplus.gov/{condition_name.lower().replace(' ', '')}.html",
        f"https://medlineplus.gov/ency/article/{slug}.htm",
    ]
    for pattern in patterns:
        try:
            resp = session.get(pattern, timeout=15)
            if resp.status_code == 200:
                content = fetch_page_content(pattern, session)
                if content and any(content.values()):
                    return content
        except:
            pass

    return None


def fetch_page_content(url, session):
    """Fetch and parse a MedlinePlus condition page."""
    try:
        resp = session.get(url, timeout=30)
        resp.raise_for_status()
        soup = BeautifulSoup(resp.text, 'html.parser')

        # Extract main content areas
        content = {}

        # Method 1: Try to find structured content with headers
        main_content = soup.find('main') or soup.find('article') or soup.find('div', id='main-content') or soup.find('div', class_='main-content')
        if main_content:
            current_section = 'general'
            content[current_section] = []

            for element in main_content.find_all(['h2', 'h3', 'h4', 'p', 'ul', 'ol', 'li']):
                text = element.get_text(strip=True)
                if not text:
                    continue

                if element.name in ['h2', 'h3', 'h4']:
                    # Use header as section name
                    current_section = text.lower()
                    if current_section not in content:
                        content[current_section] = []
                elif current_section:
                    content[current_section].append(text)

        # Method 2: Also try to find specific section IDs
        for section_id in ['summary', 'symptoms', 'causes', 'diagnosis', 'treatment', 'prevention', 'when-to-seek', 'living-with', 'related']:
            elem = soup.find(id=section_id) or soup.find('section', {'aria-labelledby': section_id})
            if elem:
                content[section_id] = [elem.get_text(strip=True)]

        # Method 3: Look for common class patterns
        for class_pattern in ['summary', 'symptoms', 'causes', 'diagnosis', 'treatment', 'prevention']:
            elems = soup.find_all(class_=lambda x: x and class_pattern in x.lower())
            if elems:
                text = ' '.join(e.get_text(strip=True) for e in elems)
                if text:
                    content[class_pattern] = [text]

        return content
    except Exception as e:
        print(f"  Error fetching {url}: {e}")
        return None


def extract_sections(page_content, condition_name):
    """Extract structured sections from page content."""
    sections = {
        'description': '',
        'symptoms': '',
        'causes': '',
        'diagnosis': '',
        'treatment': '',
        'prevention': '',
        'when_to_seek': '',
        'related': '',
        'references': []
    }

    if not page_content:
        return sections

    # Map MedlinePlus section names to our sections
    section_map = {
        'summary': 'description',
        'overview': 'description',
        'what is': 'description',
        'basics': 'description',
        'symptoms': 'symptoms',
        'signs and symptoms': 'symptoms',
        'causes': 'causes',
        'causes and risk factors': 'causes',
        'risk factors': 'causes',
        'diagnosis': 'diagnosis',
        'diagnosis and tests': 'diagnosis',
        'tests': 'diagnosis',
        'treatment': 'treatment',
        'treatments and therapies': 'treatment',
        'management': 'treatment',
        'prevention': 'prevention',
        'when to seek': 'when_to_seek',
        'when to contact': 'when_to_seek',
        'related': 'related',
        'related conditions': 'related',
        'see also': 'related',
        'specifics': 'related',
        'resources': 'related',
    }

    for key, values in page_content.items():
        key_lower = key.lower()
        for pattern, target in section_map.items():
            if pattern in key_lower:
                if values:
                    sections[target] = '\n\n'.join(v for v in values if v)
                break

    # Add reference URL
    sections['references'].append(f"MedlinePlus. {condition_name}. U.S. National Library of Medicine. Available at: https://medlineplus.gov/healthtopics.html")

    return sections


def format_section(title, content, condition_name):
    """Format a section with proper LaTeX structure."""
    if not content or not content.strip():
        return f"Information about {title.lower()} for {condition_name} will be added in a future update."

    # Clean up content
    content = re.sub(r'\s+', ' ', content).strip()

    # If content is long, split into paragraphs
    if len(content) > 500:
        # Try to split on sentences
        sentences = re.split(r'(?<=[.!?])\s+', content)
        paras = []
        current = ""
        for s in sentences:
            if len(current) + len(s) > 400:
                paras.append(current.strip())
                current = s
            else:
                current += " " + s
        if current:
            paras.append(current.strip())
        content = "\n\n".join(paras)

    return content


def generate_chapter(condition_name, sections):
    """Generate LaTeX chapter content."""
    label = slugify(condition_name)

    # Format each section
    description = format_section("Description", sections.get('description', ''), condition_name)
    symptoms = format_section("Symptoms", sections.get('symptoms', ''), condition_name)
    causes = format_section("Causes and Risk Factors", sections.get('causes', ''), condition_name)
    diagnosis = format_section("Diagnosis", sections.get('diagnosis', ''), condition_name)
    treatment = format_section("Treatment", sections.get('treatment', ''), condition_name)
    prevention = format_section("Prevention", sections.get('prevention', ''), condition_name)
    when_to_seek = format_section("When to Seek Medical Attention", sections.get('when_to_seek', ''), condition_name)
    related = format_section("Related Conditions", sections.get('related', ''), condition_name)

    # Format references
    refs = sections.get('references', [])
    ref_lines = []
    for i, ref in enumerate(refs, 1):
        ref_lines.append(f"  \\item {ref}")
    references = "\n".join(ref_lines)

    # Escape any % characters in content that could break format string
    def escape_percent(text):
        return text.replace('%', '\\%')

    return CHAPTER_TEMPLATE % {
        'title': escape_percent(condition_name),
        'label': label,
        'description': escape_percent(description),
        'symptoms': escape_percent(symptoms),
        'causes': escape_percent(causes),
        'diagnosis': escape_percent(diagnosis),
        'treatment': escape_percent(treatment),
        'prevention': escape_percent(prevention),
        'when_to_seek': escape_percent(when_to_seek),
        'related': escape_percent(related),
        'references': escape_percent(references),
    }


def update_master_file(new_conditions):
    """Add new include statements to medical_conditions.tex in alphabetical order."""
    with open(MASTER_FILE, 'r') as f:
        content = f.read()

    # Find the section with condition includes
    lines = content.split('\n')
    new_lines = []
    in_condition_section = False
    condition_lines = []
    added = set()

    for line in lines:
        if '% Condition Chapters' in line:
            in_condition_section = True
            new_lines.append(line)
            continue
        elif in_condition_section and line.startswith('\\appendix'):
            in_condition_section = False
            # Sort and add all condition lines
            all_conditions = condition_lines + [f'\\include{{chapters/condition_{slugify(c)}}}' for c in new_conditions]
            all_conditions = sorted(set(all_conditions))
            new_lines.extend(all_conditions)
            new_lines.append('')  # blank line
            new_lines.append(line)
            continue

        if in_condition_section and line.strip().startswith('\\include{chapters/condition_'):
            condition_lines.append(line)
            continue

        new_lines.append(line)

    with open(MASTER_FILE, 'w') as f:
        f.write('\n'.join(new_lines))


def main():
    print("Fetching all conditions from MedlinePlus...")
    all_conditions = fetch_medlineplus_conditions()
    print(f"Found {len(all_conditions)} conditions on MedlinePlus")

    existing = get_existing_conditions()
    print(f"Existing chapters: {len(existing)}")

    # Find missing conditions
    existing_lower = {c.lower() for c in existing}
    missing = [c for c in all_conditions if c.lower() not in existing_lower]
    print(f"Missing conditions: {len(missing)}")

    if not missing:
        print("All conditions already have chapters!")
        return

    # Show first 20 missing
    print("\nFirst 20 missing:")
    for c in missing[:20]:
        print(f"  - {c}")

    # Process missing conditions
    session = requests.Session()
    session.headers.update({'User-Agent': 'Mozilla/5.0 (Medical Reference Bot)'})

    new_chapters = []
    for i, condition in enumerate(missing):
        print(f"\n[{i+1}/{len(missing)}] Processing: {condition}")

        # Fetch condition page
        page_content = fetch_condition_page(condition)
        if not page_content:
            print(f"  Could not fetch page, skipping")
            continue

        # Extract sections
        sections = extract_sections(page_content, condition)

        # Generate chapter
        chapter_content = generate_chapter(condition, sections)

        # Write chapter file
        filename = f"condition_{slugify(condition)}.tex"
        filepath = CHAPTERS_DIR / filename
        with open(filepath, 'w') as f:
            f.write(chapter_content)

        print(f"  Created: {filename}")
        new_chapters.append(condition)

        # Be polite
        time.sleep(0.3)

    # Update master file
    if new_chapters:
        print(f"\nUpdating master file with {len(new_chapters)} new conditions...")
        update_master_file(new_chapters)
        print("Done!")


if __name__ == '__main__':
    main()
