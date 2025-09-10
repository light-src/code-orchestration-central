#!/usr/bin/env python3
"""
Initial Issues Creator
Creates initial development issues for new service repositories
"""

import argparse
import json
import os
import sys
import requests
from typing import List, Dict

class IssueCreator:
    def __init__(self, github_token: str):
        self.token = github_token
        self.headers = {
            'Authorization': f'token {github_token}',
            'Accept': 'application/vnd.github.v3+json'
        }
        self.api_base = 'https://api.github.com'
    
    def create_issue(self, org: str, repo: str, title: str, body: str, labels: List[str]) -> bool:
        """Create a GitHub issue"""
        
        url = f"{self.api_base}/repos/{org}/{repo}/issues"
        
        data = {
            'title': title,
            'body': body,
            'labels': labels
        }
        
        response = requests.post(url, json=data, headers=self.headers)
        
        if response.status_code == 201:
            issue_data = response.json()
            print(f"✅ Issue #{issue_data['number']}: {title}")
            return True
        else:
            print(f"❌ Failed to create issue: {title}")
            print(f"   Error: {response.text}")
            return False
    
    def create_issues_from_features(self, org: str, repo: str, features: List[Dict]) -> int:
        """Create issues from feature list"""
        
        created_count = 0
        
        for feature in features:
            title = feature.get('title', 'Untitled Feature')
            labels = feature.get('labels', ['feature', 'automated'])
            
            # Generate detailed body based on feature title
            body = self._generate_issue_body(title, labels)
            
            if self.create_issue(org, repo, title, body, labels):
                created_count += 1
        
        return created_count
    
    def _generate_issue_body(self, title: str, labels: List[str]) -> str:
        """Generate detailed issue body"""
        
        body = f"""## 🤖 Automated Development Task

This issue will be automatically implemented by the development bot.

### 📋 Description

{self._expand_description(title)}

### ✅ Acceptance Criteria

{self._generate_acceptance_criteria(title, labels)}

### 🔧 Technical Requirements

{self._generate_technical_requirements(title, labels)}

### 🪧 Automated Implementation

The development bot will:
1. Analyze these requirements
2. Generate the implementation
3. Write tests
4. Create a pull request

---
*Labels: {', '.join(labels)}*
"""
        return body
    
    def _expand_description(self, title: str) -> str:
        """Expand title into a detailed description"""
        
        descriptions = {
            'Setup project structure': 'Initialize the project with proper directory structure, configuration files, and basic dependencies.',
            'Implement core business logic': 'Develop the main functionality that defines the service\'s purpose and value proposition.',
            'Add error handling': 'Implement comprehensive error handling with proper logging, recovery mechanisms, and user-friendly error messages.',
            'Create unit tests': 'Write comprehensive unit tests covering all major functions with at least 80% code coverage.',
            'Setup CI/CD pipeline': 'Configure continuous integration and deployment workflows for automated testing and deployment.',
            'Implement RESTful endpoints': 'Create well-structured REST API endpoints following OpenAPI specifications.',
            'Add authentication middleware': 'Implement secure authentication using JWT tokens or OAuth2 flow.',
            'Setup API documentation': 'Generate and configure interactive API documentation using Swagger/OpenAPI.',
            'Create UI components': 'Build reusable, accessible UI components following design system guidelines.',
            'Implement routing': 'Setup client-side routing with proper navigation guards and lazy loading.',
            'Add state management': 'Implement centralized state management for consistent data flow.',
            'Setup data pipeline': 'Create ETL processes for data ingestion, transformation, and storage.',
            'Implement data transformations': 'Build data processing logic for cleaning, normalization, and enrichment.',
            'Add data validation': 'Implement schema validation and data quality checks.'
        }
        
        # Find matching description or generate generic one
        for key, desc in descriptions.items():
            if key.lower() in title.lower():
                return desc
        
        # Generic description
        return f"Implement the functionality described in the title: {title}"
    
    def _generate_acceptance_criteria(self, title: str, labels: List[str]) -> str:
        """Generate acceptance criteria based on title and labels"""
        
        criteria = []
        
        # Base criteria
        criteria.append("- [ ] Code compiles without errors")
        criteria.append("- [ ] All tests pass")
        criteria.append("- [ ] Code follows project conventions")
        
        # Label-specific criteria
        if 'api' in labels:
            criteria.append("- [ ] API endpoints respond correctly")
            criteria.append("- [ ] Request/response validation works")
        
        if 'frontend' in labels:
            criteria.append("- [ ] UI renders without errors")
            criteria.append("- [ ] Components are responsive")
        
        if 'testing' in labels:
            criteria.append("- [ ] Test coverage > 80%")
            criteria.append("- [ ] All edge cases covered")
        
        if 'security' in labels:
            criteria.append("- [ ] Security best practices followed")
            criteria.append("- [ ] No sensitive data exposed")
        
        if 'data' in labels:
            criteria.append("- [ ] Data validation implemented")
            criteria.append("- [ ] Error handling for data issues")
        
        return '\n'.join(criteria)
    
    def _generate_technical_requirements(self, title: str, labels: List[str]) -> str:
        """Generate technical requirements"""
        
        requirements = []
        
        # Title-based requirements
        if 'test' in title.lower():
            requirements.append("- Use appropriate testing framework")
            requirements.append("- Include unit and integration tests")
            requirements.append("- Mock external dependencies")
        
        if 'api' in title.lower() or 'endpoint' in title.lower():
            requirements.append("- Follow RESTful principles")
            requirements.append("- Include proper HTTP status codes")
            requirements.append("- Implement request validation")
        
        if 'auth' in title.lower():
            requirements.append("- Use secure token generation")
            requirements.append("- Implement proper session management")
            requirements.append("- Include rate limiting")
        
        if 'ui' in title.lower() or 'component' in title.lower():
            requirements.append("- Ensure accessibility (WCAG 2.1 AA)")
            requirements.append("- Support responsive design")
            requirements.append("- Include proper prop validation")
        
        if 'data' in title.lower():
            requirements.append("- Implement data validation")
            requirements.append("- Handle large datasets efficiently")
            requirements.append("- Include error recovery mechanisms")
        
        if not requirements:
            requirements.append("- Follow project coding standards")
            requirements.append("- Include appropriate documentation")
            requirements.append("- Ensure backward compatibility")
        
        return '\n'.join(requirements)

def main():
    parser = argparse.ArgumentParser(description='Create initial issues for service')
    parser.add_argument('--repo-name', required=True)
    parser.add_argument('--features', required=True)
    
    args = parser.parse_args()
    
    github_token = os.environ.get('GITHUB_TOKEN')
    if not github_token:
        print("Error: GITHUB_TOKEN not set", file=sys.stderr)
        sys.exit(1)
    
    try:
        features = json.loads(args.features) if args.features.startswith('[') else []
        
        if not features:
            print("No features to create issues for")
            sys.exit(0)
        
        creator = IssueCreator(github_token)
        
        # Create issues
        created = creator.create_issues_from_features('code-orchestration', args.repo_name, features)
        
        print(f"\n🎉 Created {created} issues in {args.repo_name}")
        
        # Output for GitHub Actions
        print(f"::set-output name=issues_created::{created}")
        
    except Exception as e:
        print(f"Error creating issues: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == '__main__':
    main()