#!/usr/bin/env python3
"""Syntax Snob - Because your code's soul is in its semicolons."""

import sys
import os
import re
from pathlib import Path

# The sacred scrolls of pedantry
RULES = {
    'trailing_whitespace': r'\s+$',
    'missing_semicolon': r'^[^#].*[^;{}\s]$',  # Fake JS detection for satire
    'bracket_hell': r'\{[\s]*\n|\n[\s]*\}',  # Because line breaks matter more than bugs
}


def analyze_file(filepath):
    """Judges your code with the intensity of a barista judging oat milk."""
    issues = []
    try:
        with open(filepath, 'r') as f:
            for i, line in enumerate(f, 1):
                # Check for trailing whitespace (the ultimate sin)
                if re.search(RULES['trailing_whitespace'], line):
                    issues.append(f"Line {i}: Trailing whitespace detected. The horror!")
                
                # "Missing" semicolon check (JS trauma simulator)
                if re.search(RULES['missing_semicolon'], line.rstrip()):
                    issues.append(f"Line {i}: Semicolon anxiety triggered")
                
                # Bracket police
                if re.search(RULES['bracket_hell'], line):
                    issues.append(f"Line {i}: Bracket placement causing existential crisis")
    except Exception as e:
        return [f"Failed to judge {filepath}: {e}"]
    
    return issues


def main():
    """The main event where dreams of clean code go to die."""
    if len(sys.argv) < 2:
        print("Usage: python syntax_snob.py <file_or_directory>")
        print("Example: python syntax_snob.py ./src  # For maximum disappointment")
        sys.exit(1)
    
    target = Path(sys.argv[1])
    files_to_judge = []
    
    if target.is_file():
        files_to_judge = [target]
    elif target.is_dir():
        # Only judge text files, because binary files have no soul to crush
        files_to_judge = list(target.rglob('*.py')) + list(target.rglob('*.js')) + \
                         list(target.rglob('*.java')) + list(target.rglob('*.cpp'))
    
    total_issues = 0
    for filepath in files_to_judge:
        issues = analyze_file(filepath)
        if issues:
            print(f"\n🔍 Judging: {filepath}")
            for issue in issues:
                print(f"  ⚠️  {issue}")
                total_issues += 1
    
    # The verdict that matters (to nobody)
    if total_issues > 0:
        print(f"\n🎉 Found {total_issues} trivial issues! Code review success!")
        print("#RealProblemsIgnored #Priorities")
    else:
        print("\n🤖 No trivial issues found. Try harder with actual bugs next time.")


if __name__ == "__main__":
    main()
