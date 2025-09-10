#!/usr/bin/env python3
"""
Service Request Parser
Parses GitHub issue body to extract service requirements
"""

import argparse
import json
import yaml
import re
import sys

def parse_issue_body(body: str) -> dict:
    """Parse the issue body formatted by the issue template"""
    
    result = {
        'service_name': '',
        'service_type': '',
        'requirements': [],
        'technical_preferences': '',
        'priority': 'Medium',
        'integration': [],
        'features': []
    }
    
    # Parse service name
    name_match = re.search(r'### Service Name\s*\n+(.+)', body)
    if name_match:
        result['service_name'] = name_match.group(1).strip()
    
    # Parse service type
    type_match = re.search(r'### Service Type\s*\n+(.+)', body)
    if type_match:
        result['service_type'] = type_match.group(1).strip()
    
    # Parse requirements
    req_match = re.search(r'### Requirements\s*\n+([\s\S]+?)(?=###|$)', body)
    if req_match:
        requirements = req_match.group(1).strip()
        result['requirements'] = [r.strip('- ').strip() for r in requirements.split('\n') if r.strip()]
    
    # Parse technical preferences
    tech_match = re.search(r'### Technical Preferences.*?\n+([\s\S]+?)(?=###|$)', body)
    if tech_match:
        result['technical_preferences'] = tech_match.group(1).strip()
    
    # Parse priority
    priority_match = re.search(r'### Priority\s*\n+(.+)', body)
    if priority_match:
        result['priority'] = priority_match.group(1).strip()
    
    # Parse integration requirements
    int_match = re.search(r'### Integration Requirements\s*\n+([\s\S]+?)(?=###|$)', body)
    if int_match:
        integrations = int_match.group(1).strip()
        result['integration'] = [i.strip('- ').strip() for i in integrations.split('\n') if i.strip()]
    
    # Parse required features
    features_match = re.search(r'### Required Features\s*\n+([\s\S]+?)(?=###|$)', body)
    if features_match:
        features = features_match.group(1).strip()
        # Look for checked boxes [x]
        checked_features = re.findall(r'- \[x\] (.+)', features, re.IGNORECASE)
        result['features'] = checked_features
    
    return result

def main():
    parser = argparse.ArgumentParser(description='Parse service request from issue')
    parser.add_argument('--issue-body', required=True, help='Issue body content')
    parser.add_argument('--issue-number', required=True, help='Issue number')
    
    args = parser.parse_args()
    
    try:
        parsed = parse_issue_body(args.issue_body)
        
        # Validate required fields
        if not parsed['service_name']:
            print("Error: Service name is required", file=sys.stderr)
            sys.exit(1)
        
        if not parsed['service_type']:
            print("Error: Service type is required", file=sys.stderr)
            sys.exit(1)
        
        # Sanitize service name for use in repo names
        parsed['service_name'] = re.sub(r'[^a-zA-Z0-9-]', '-', parsed['service_name'].lower())
        
        # Output for GitHub Actions
        print(f"::set-output name=service_name::{parsed['service_name']}")
        print(f"::set-output name=service_type::{parsed['service_type']}")
        print(f"::set-output name=requirements::{json.dumps(parsed['requirements'])}")
        print(f"::set-output name=priority::{parsed['priority']}")
        print(f"::set-output name=features::{json.dumps(parsed['features'])}")
        print(f"::set-output name=integration::{json.dumps(parsed['integration'])}")
        
        # Also save to file for next steps
        with open('service_request.json', 'w') as f:
            json.dump(parsed, f, indent=2)
        
        print(f"\nParsed service request for: {parsed['service_name']}")
        print(f"Type: {parsed['service_type']}")
        print(f"Requirements: {len(parsed['requirements'])} items")
        print(f"Features: {', '.join(parsed['features'])}")
        
    except Exception as e:
        print(f"Error parsing issue: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == '__main__':
    main()