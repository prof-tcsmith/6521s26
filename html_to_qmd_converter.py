#!/usr/bin/env python3
"""
Convert Quarto-rendered HTML files back to Quarto .qmd source format.
Extracts main content, preserving structure and converting to Markdown.
"""

from bs4 import BeautifulSoup, NavigableString
import re
import sys

def extract_code_block(element):
    """Extract code from a code block."""
    code_elem = element.find('code')
    if code_elem:
        # Get the language from class (e.g., 'language-python', 'sourceCode python')
        lang = ''
        if code_elem.get('class'):
            for cls in code_elem.get('class', []):
                if cls.startswith('language-'):
                    lang = cls.replace('language-', '')
                    break
                elif cls == 'python' or cls == 'r' or cls == 'bash':
                    lang = cls
                    break
                elif cls == 'sourceCode':
                    # Check if there's a language in the parent or next class
                    classes = code_elem.get('class', [])
                    for c in classes:
                        if c in ['python', 'r', 'bash', 'julia', 'javascript']:
                            lang = c
                            break

        # If no language found, try to detect from content
        if not lang:
            code_text = code_elem.get_text()
            if 'import ' in code_text or 'def ' in code_text or 'print(' in code_text:
                lang = 'python'

        code_text = code_elem.get_text()
        return f"```{lang}\n{code_text}\n```"
    return element.get_text()

def convert_element_to_markdown(element, level=0):
    """Recursively convert HTML elements to Markdown."""
    if isinstance(element, NavigableString):
        text = str(element).strip()
        return text if text else ''

    result = []
    tag = element.name

    # Handle different HTML tags
    if tag in ['h1', 'h2', 'h3', 'h4', 'h5', 'h6']:
        level = int(tag[1])
        text = element.get_text(strip=True)
        result.append(f"\n{'#' * level} {text}\n")

    elif tag == 'p':
        text = ''.join(convert_element_to_markdown(child) for child in element.children)
        if text.strip():
            result.append(f"\n{text}\n")

    elif tag == 'pre':
        result.append('\n' + extract_code_block(element) + '\n')

    elif tag == 'code' and element.parent.name != 'pre':
        # Inline code
        result.append(f"`{element.get_text()}`")

    elif tag in ['ul', 'ol']:
        result.append('\n')
        for i, li in enumerate(element.find_all('li', recursive=False)):
            prefix = '-' if tag == 'ul' else f"{i+1}."
            li_text = ''.join(convert_element_to_markdown(child) for child in li.children).strip()
            result.append(f"{prefix} {li_text}\n")
        result.append('\n')

    elif tag == 'li':
        # Handled by ul/ol
        pass

    elif tag == 'blockquote':
        inner = ''.join(convert_element_to_markdown(child) for child in element.children)
        lines = inner.strip().split('\n')
        result.append('\n')
        for line in lines:
            if line.strip():
                result.append(f"> {line}\n")
        result.append('\n')

    elif tag == 'strong' or tag == 'b':
        text = element.get_text()
        result.append(f"**{text}**")

    elif tag == 'em' or tag == 'i':
        text = element.get_text()
        result.append(f"*{text}*")

    elif tag == 'a':
        text = element.get_text()
        href = element.get('href', '')
        result.append(f"[{text}]({href})")

    elif tag == 'table':
        result.append('\n' + convert_table_to_markdown(element) + '\n')

    elif tag in ['div', 'section', 'article', 'main']:
        # Check for callout blocks
        classes = element.get('class', [])
        if any('callout' in str(c) for c in classes):
            # Skip internal callout structure divs
            if any(cls in ['callout-header', 'callout-icon-container', 'callout-title-container',
                          'callout-body-container', 'callout-body'] for cls in classes):
                # Just process children without wrapper
                for child in element.children:
                    result.append(convert_element_to_markdown(child))
            else:
                # Main callout div
                callout_type = 'note'
                for c in classes:
                    if 'callout-' in str(c) and not c.startswith('callout-style'):
                        callout_type = str(c).replace('callout-', '')
                        break

                # Get title if present
                title_elem = element.find(class_='callout-title-container') or element.find(class_='callout-title')
                title = ''
                if title_elem:
                    title_text = title_elem.get_text(strip=True)
                    if title_text:
                        title = f'\n## {title_text}\n'

                # Get body content
                body_elem = element.find(class_='callout-body-container') or element.find(class_='callout-body')
                if body_elem:
                    inner = ''.join(convert_element_to_markdown(child) for child in body_elem.children)
                else:
                    inner = ''.join(convert_element_to_markdown(child) for child in element.children)

                result.append(f"\n:::: {{.callout-{callout_type}}}{title}{inner}\n::::\n")
        else:
            # Just process children
            for child in element.children:
                result.append(convert_element_to_markdown(child))

    elif tag == 'br':
        result.append('\n')

    elif tag in ['script', 'style', 'nav', 'header', 'footer']:
        # Skip these
        pass

    else:
        # For other tags, just process children
        for child in element.children:
            result.append(convert_element_to_markdown(child))

    return ''.join(result)

def convert_table_to_markdown(table):
    """Convert HTML table to Markdown table."""
    rows = []

    # Get headers
    thead = table.find('thead')
    if thead:
        header_row = thead.find('tr')
        if header_row:
            headers = [th.get_text(strip=True) for th in header_row.find_all(['th', 'td'])]
            rows.append('| ' + ' | '.join(headers) + ' |')
            rows.append('| ' + ' | '.join(['---'] * len(headers)) + ' |')

    # Get body rows
    tbody = table.find('tbody') or table
    for tr in tbody.find_all('tr', recursive=False):
        if tr.parent.name == 'thead':
            continue
        cells = [td.get_text(strip=True) for td in tr.find_all(['td', 'th'])]
        if cells:
            rows.append('| ' + ' | '.join(cells) + ' |')

    return '\n'.join(rows)

def html_to_qmd(html_file, output_file):
    """Convert HTML file to Quarto .qmd format."""
    with open(html_file, 'r', encoding='utf-8') as f:
        soup = BeautifulSoup(f.read(), 'html.parser')

    # Extract title
    title = 'Document'
    title_tag = soup.find('title')
    if title_tag:
        title = title_tag.get_text()

    # Also check for h1 in main content
    main_content = soup.find('main') or soup.find('div', {'id': 'quarto-content'}) or soup.find('article')
    if main_content:
        h1 = main_content.find('h1')
        if h1:
            title = h1.get_text(strip=True)
            # Remove the h1 so it doesn't appear twice
            h1.decompose()

    # Create YAML frontmatter
    yaml = f"""---
title: "{title}"
format: html
---
"""

    # Extract and convert content
    if main_content:
        markdown_content = convert_element_to_markdown(main_content)
    else:
        # Fallback: try to find body content
        body = soup.find('body')
        if body:
            markdown_content = convert_element_to_markdown(body)
        else:
            markdown_content = "Content extraction failed."

    # Clean up excessive newlines
    markdown_content = re.sub(r'\n{3,}', '\n\n', markdown_content)
    markdown_content = markdown_content.strip()

    # Write output
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(yaml)
        f.write('\n')
        f.write(markdown_content)
        f.write('\n')

    print(f"Converted {html_file} -> {output_file}")

if __name__ == '__main__':
    if len(sys.argv) != 3:
        print("Usage: python html_to_qmd_converter.py input.html output.qmd")
        sys.exit(1)

    html_to_qmd(sys.argv[1], sys.argv[2])
