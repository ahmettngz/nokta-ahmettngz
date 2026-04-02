#!/usr/bin/env python3
"""
validate_protocol.py — NAIM Program.md Protocol Validator

Checks if a Markdown file adheres to the AI Agent Protocol for Program.md Generation.
- H1: App Name
- H2: Nodes
- H3: Modules
- Syntax: [Text](goto:node), [Text](call:fn)
- Variables: {var_name}

Usage:
    python scripts/validate_protocol.py path/to/program.md
"""

import sys
import re
import os

def validate_markdown(file_path: str) -> bool:
    if not os.path.exists(file_path):
        print(f"ERROR: File not found: {file_path}")
        return False

    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()

    lines = content.split("\n")
    errors = []

    # 1. H1 Check (Application Name)
    h1_count = len([line for line in lines if line.startswith("# ")])
    if h1_count != 1:
        errors.append(f"Expected exactly 1 H1 title, found {h1_count}")

    # 2. H2 Check (Nodes/Screens)
    h2_count = len([line for line in lines if line.startswith("## ")])
    if h2_count < 1:
        errors.append("Expected at least 1 H2 (Node/Screen), found 0")

    # 3. Action Syntax Check
    # [Button Text](goto:node_id) or (call:function_name)
    actions = re.findall(r"\[.*?\]\((goto:|call:).*?\)", content)
    total_links = re.findall(r"\[.*?\]\(.*?\)", content)
    
    # Check if there are any malformed actions (e.g. goto without colon)
    malformed_actions = re.findall(r"\[.*?\]\((goto|call)[^:].*?\)", content)
    if malformed_actions:
        errors.append(f"Found malformed actions (missing colon?): {malformed_actions}")

    # Check for hybrid actions
    hybrid_actions = re.findall(r"\[.*?\]\(call:.*?;goto:.*?\)", content)
    
    # 4. Variable Syntax Check
    variables = re.findall(r"\{[a-z0-9_]+\}", content)

    # 5. Output Report
    print(f"--- Protocol Validation Report: {os.path.basename(file_path)} ---")
    print(f"H1 Count: {h1_count}")
    print(f"H2 (Nodes): {h2_count}")
    print(f"Total Actions: {len(actions)}")
    print(f"Total Variables: {len(variables)}")
    
    if errors:
        print("\n❌ VALIDATION FAILED:")
        for err in errors:
            print(f"- {err}")
        return False
    else:
        print("\n✅ VALIDATION PASSED")
        return True

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python scripts/validate_protocol.py <markdown_file>")
        sys.exit(1)
    
    success = validate_markdown(sys.argv[1])
    sys.exit(0 if success else 1)
