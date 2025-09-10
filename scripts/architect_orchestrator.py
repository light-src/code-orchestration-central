#!/usr/bin/env python3
"""
Architect Orchestrator
Analyzes service requirements and determines optimal tech stack
"""

import argparse
import json
import os
import sys
from typing import Dict, List, Tuple
import anthropic

class ArchitectPersona:
    """Architect persona for technology stack selection"""
    
    def __init__(self, api_key: str):
        self.client = anthropic.Anthropic(api_key=api_key)
        
        # Technology stack decision matrix
        self.tech_stacks = {
            'API Service': {
                'performance': {'backend': 'Go', 'framework': 'Gin', 'test': 'testing'},
                'rapid': {'backend': 'Python', 'framework': 'FastAPI', 'test': 'pytest'}
            },
            'Web Application': {
                'modern': {'frontend': 'React', 'framework': 'Next.js', 'test': 'jest'},
                'simple': {'frontend': 'Vue', 'framework': 'Nuxt', 'test': 'vitest'}
            },
            'Data Processing': {
                'default': {'backend': 'Python', 'libs': 'pandas,numpy,scipy', 'test': 'pytest'}
            },
            'Real-time Service': {
                'default': {'backend': 'Go', 'framework': 'gorilla/websocket', 'test': 'testing'}
            },
            'Admin Dashboard': {
                'rapid': {'backend': 'Python', 'framework': 'Streamlit', 'test': 'pytest'},
                'interactive': {'backend': 'Python', 'framework': 'Gradio', 'test': 'pytest'}
            },
            'Microservice': {
                'performance': {'backend': 'Go', 'framework': 'Echo', 'test': 'testing'},
                'ecosystem': {'backend': 'Python', 'framework': 'Flask', 'test': 'pytest'}
            },
            'CLI Tool': {
                'performance': {'backend': 'Go', 'framework': 'cobra', 'test': 'testing'},
                'scripting': {'backend': 'Python', 'framework': 'click', 'test': 'pytest'}
            },
            'Library/Package': {
                'systems': {'backend': 'Go', 'test': 'testing'},
                'general': {'backend': 'Python', 'test': 'pytest'}
            }
        }
    
    def analyze_requirements(self, service_type: str, requirements: List[str], 
                            preferences: str = '') -> Dict:
        """Analyze requirements and select optimal tech stack"""
        
        # Keywords for stack selection
        performance_keywords = ['performance', 'fast', 'concurrent', 'realtime', 'scale']
        rapid_keywords = ['quick', 'prototype', 'mvp', 'simple', 'rapid']
        data_keywords = ['data', 'analytics', 'ml', 'ai', 'processing']
        
        # Analyze requirements text
        req_text = ' '.join(requirements).lower()
        pref_text = preferences.lower()
        combined = req_text + ' ' + pref_text
        
        # Select stack based on analysis
        stack_options = self.tech_stacks.get(service_type, {})
        
        if not stack_options:
            return self._default_stack()
        
        # Decision logic
        selected_variant = 'default'
        
        if len(stack_options) > 1:
            if any(kw in combined for kw in performance_keywords):
                selected_variant = 'performance' if 'performance' in stack_options else 'default'
            elif any(kw in combined for kw in rapid_keywords):
                selected_variant = 'rapid' if 'rapid' in stack_options else 'simple'
            elif 'go' in combined or 'golang' in combined:
                selected_variant = 'performance' if 'performance' in stack_options else 'systems'
            elif 'python' in combined:
                selected_variant = 'rapid' if 'rapid' in stack_options else 'ecosystem'
            elif 'react' in combined:
                selected_variant = 'modern'
            elif 'vue' in combined:
                selected_variant = 'simple'
            else:
                # Default to first available option
                selected_variant = list(stack_options.keys())[0]
        
        selected_stack = stack_options.get(selected_variant, stack_options.get('default', {}))
        
        return {
            'stack': selected_stack,
            'variant': selected_variant,
            'reasoning': self._generate_reasoning(service_type, selected_stack, requirements)
        }
    
    def _default_stack(self) -> Dict:
        """Return default stack when type is unknown"""
        return {
            'stack': {'backend': 'Python', 'framework': 'FastAPI', 'test': 'pytest'},
            'variant': 'default',
            'reasoning': 'Using default Python/FastAPI stack for flexibility'
        }
    
    def _generate_reasoning(self, service_type: str, stack: Dict, requirements: List[str]) -> str:
        """Generate reasoning for stack selection"""
        backend = stack.get('backend', 'Python')
        framework = stack.get('framework', '')
        
        reasoning = f"Selected {backend}"
        if framework:
            reasoning += f" with {framework}"
        reasoning += f" for {service_type} based on:"
        
        if backend == 'Go':
            reasoning += " Performance requirements, concurrent processing needs, and compilation benefits."
        elif backend == 'Python':
            reasoning += " Rapid development capabilities, extensive ecosystem, and ease of maintenance."
        
        if 'React' in str(stack.values()):
            reasoning += " Modern component-based UI with excellent ecosystem."
        elif 'Vue' in str(stack.values()):
            reasoning += " Simple learning curve and progressive framework approach."
        
        return reasoning
    
    def generate_features(self, service_type: str, requirements: List[str]) -> List[Dict]:
        """Generate initial feature issues based on requirements"""
        
        base_features = [
            {'title': 'Setup project structure and dependencies', 'labels': ['setup', 'automated']},
            {'title': 'Implement core business logic', 'labels': ['feature', 'automated']},
            {'title': 'Add error handling and validation', 'labels': ['enhancement', 'automated']},
            {'title': 'Create unit tests', 'labels': ['testing', 'automated']},
            {'title': 'Setup CI/CD pipeline', 'labels': ['devops', 'automated']}
        ]
        
        # Add service-type specific features
        if 'API' in service_type:
            base_features.extend([
                {'title': 'Implement RESTful endpoints', 'labels': ['api', 'automated']},
                {'title': 'Add authentication middleware', 'labels': ['security', 'automated']},
                {'title': 'Setup API documentation', 'labels': ['documentation', 'automated']}
            ])
        elif 'Web' in service_type:
            base_features.extend([
                {'title': 'Create UI components', 'labels': ['frontend', 'automated']},
                {'title': 'Implement routing', 'labels': ['frontend', 'automated']},
                {'title': 'Add state management', 'labels': ['frontend', 'automated']}
            ])
        elif 'Data' in service_type:
            base_features.extend([
                {'title': 'Setup data pipeline', 'labels': ['data', 'automated']},
                {'title': 'Implement data transformations', 'labels': ['data', 'automated']},
                {'title': 'Add data validation', 'labels': ['data', 'automated']}
            ])
        
        # Parse specific requirements
        for req in requirements[:5]:  # Limit to 5 custom features
            if len(req) > 10:
                base_features.append({
                    'title': f'Implement: {req[:100]}',
                    'labels': ['feature', 'automated', 'custom']
                })
        
        return base_features

def main():
    parser = argparse.ArgumentParser(description='Architect orchestrator for service creation')
    parser.add_argument('--service-name', required=True)
    parser.add_argument('--service-type', required=True)
    parser.add_argument('--requirements', required=True)
    parser.add_argument('--org-name', default='code-orchestration')
    
    args = parser.parse_args()
    
    api_key = os.environ.get('ANTHROPIC_API_KEY')
    if not api_key:
        print("Error: ANTHROPIC_API_KEY not set", file=sys.stderr)
        sys.exit(1)
    
    try:
        # Parse requirements
        requirements = json.loads(args.requirements) if args.requirements.startswith('[') else [args.requirements]
        
        # Initialize architect
        architect = ArchitectPersona(api_key)
        
        # Analyze and select tech stack
        analysis = architect.analyze_requirements(args.service_type, requirements)
        
        # Generate features
        features = architect.generate_features(args.service_type, requirements)
        
        # Prepare output
        tech_stack_str = json.dumps(analysis['stack'])
        template_type = analysis['variant']
        
        # Output for GitHub Actions
        print(f"::set-output name=tech_stack::{tech_stack_str}")
        print(f"::set-output name=template_type::{template_type}")
        print(f"::set-output name=features::{json.dumps(features)}")
        print(f"::set-output name=issue_count::{len(features)}")
        
        # Save detailed analysis
        output = {
            'service_name': args.service_name,
            'service_type': args.service_type,
            'tech_stack': analysis['stack'],
            'template_type': template_type,
            'reasoning': analysis['reasoning'],
            'features': features
        }
        
        with open('architect_decision.json', 'w') as f:
            json.dump(output, f, indent=2)
        
        print(f"\n🏗️ Architect Analysis Complete")
        print(f"Service: {args.service_name}")
        print(f"Tech Stack: {analysis['stack']}")
        print(f"Reasoning: {analysis['reasoning']}")
        print(f"Features to implement: {len(features)}")
        
    except Exception as e:
        print(f"Error in architect analysis: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == '__main__':
    main()