#!/usr/bin/env python3
"""
Repository Creator
Creates and initializes service repositories with selected tech stack
"""

import argparse
import json
import os
import sys
import requests
from typing import Dict

class RepositoryCreator:
    def __init__(self, github_token: str):
        self.token = github_token
        self.headers = {
            'Authorization': f'token {github_token}',
            'Accept': 'application/vnd.github.v3+json'
        }
        self.api_base = 'https://api.github.com'
    
    def create_repository(self, org: str, repo_name: str, description: str) -> bool:
        """Create a new GitHub repository"""
        
        url = f"{self.api_base}/orgs/{org}/repos"
        
        data = {
            'name': repo_name,
            'description': description,
            'private': False,
            'has_issues': True,
            'has_projects': True,
            'has_wiki': False,
            'auto_init': True,
            'gitignore_template': self._get_gitignore_template(repo_name),
            'license_template': 'mit'
        }
        
        response = requests.post(url, json=data, headers=self.headers)
        
        if response.status_code == 201:
            print(f"✅ Repository created: {repo_name}")
            return True
        elif response.status_code == 422:
            print(f"⚠️ Repository {repo_name} already exists")
            return True
        else:
            print(f"❌ Failed to create repository: {response.text}")
            return False
    
    def _get_gitignore_template(self, tech_stack: str) -> str:
        """Get appropriate gitignore template based on tech stack"""
        if 'go' in tech_stack.lower():
            return 'Go'
        elif 'python' in tech_stack.lower():
            return 'Python'
        elif 'node' in tech_stack.lower() or 'react' in tech_stack.lower():
            return 'Node'
        return ''
    
    def initialize_structure(self, org: str, repo_name: str, tech_stack: Dict) -> bool:
        """Initialize repository with basic structure"""
        
        backend = tech_stack.get('backend', '')
        frontend = tech_stack.get('frontend', '')
        framework = tech_stack.get('framework', '')
        
        # Create initial README
        readme_content = self._generate_readme(repo_name, tech_stack)
        self._create_file(org, repo_name, 'README.md', readme_content)
        
        # Create directory structure based on tech stack
        if backend == 'Go':
            self._setup_go_structure(org, repo_name, framework)
        elif backend == 'Python':
            self._setup_python_structure(org, repo_name, framework)
        
        if frontend:
            self._setup_frontend_structure(org, repo_name, frontend)
        
        return True
    
    def _generate_readme(self, repo_name: str, tech_stack: Dict) -> str:
        """Generate initial README content"""
        return f"""# {repo_name}

## 🚀 Automated Service

This service was automatically generated and is maintained by the Code Orchestration Pipeline.

## 🔧 Tech Stack

- **Backend**: {tech_stack.get('backend', 'N/A')}
- **Framework**: {tech_stack.get('framework', 'N/A')}
- **Testing**: {tech_stack.get('test', 'N/A')}
- **Frontend**: {tech_stack.get('frontend', 'N/A')}

## 🤖 Automation

This repository uses automated development:
- Issues trigger automatic code generation
- Pull requests are created automatically
- Code reviews are performed by QA personas
- Tests are written and executed automatically

## 🛠️ Development

### Local Setup

```bash
git clone https://github.com/code-orchestration/{repo_name}.git
cd {repo_name}
# Follow tech-stack specific setup below
```

### Automated Workflow

1. Create an issue with the `feature` label
2. The development bot will automatically:
   - Analyze requirements
   - Generate code
   - Create tests
   - Submit a pull request
3. QA bot reviews and merges if tests pass

## 📦 Deployment

Deployment is handled automatically through CI/CD pipelines.

## 📄 License

MIT
"""
    
    def _create_file(self, org: str, repo: str, path: str, content: str) -> bool:
        """Create a file in the repository"""
        
        url = f"{self.api_base}/repos/{org}/{repo}/contents/{path}"
        
        import base64
        encoded_content = base64.b64encode(content.encode()).decode()
        
        data = {
            'message': f'Initialize {path}',
            'content': encoded_content
        }
        
        response = requests.put(url, json=data, headers=self.headers)
        return response.status_code in [201, 200]
    
    def _setup_go_structure(self, org: str, repo: str, framework: str):
        """Setup Go project structure"""
        
        # Create go.mod
        go_mod = f"""module github.com/{org}/{repo}

go 1.21

require (
    // Dependencies will be added automatically
)
"""
        self._create_file(org, repo, 'go.mod', go_mod)
        
        # Create main.go
        main_go = """package main

import (
    "fmt"
    "log"
)

func main() {
    fmt.Println("Service initialized")
    log.Println("Automated service ready")
}
"""
        self._create_file(org, repo, 'cmd/main.go', main_go)
        
        # Create Makefile
        makefile = """# Makefile for Go service

.PHONY: build test run clean

build:
	go build -o bin/service cmd/main.go

test:
	go test -v ./...

run:
	go run cmd/main.go

clean:
	rm -rf bin/
"""
        self._create_file(org, repo, 'Makefile', makefile)
    
    def _setup_python_structure(self, org: str, repo: str, framework: str):
        """Setup Python project structure"""
        
        # Create requirements.txt
        requirements = self._get_python_requirements(framework)
        self._create_file(org, repo, 'requirements.txt', requirements)
        
        # Create main.py
        main_py = self._get_python_main(framework)
        self._create_file(org, repo, 'src/main.py', main_py)
        
        # Create setup.py
        setup_py = f"""from setuptools import setup, find_packages

setup(
    name="{repo}",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        # Dependencies from requirements.txt
    ],
)
"""
        self._create_file(org, repo, 'setup.py', setup_py)
    
    def _get_python_requirements(self, framework: str) -> str:
        """Get Python requirements based on framework"""
        
        base = "pytest>=7.0.0\npytest-cov>=4.0.0\nblack>=23.0.0\nflake8>=6.0.0\n"
        
        if framework == 'FastAPI':
            return base + "fastapi>=0.100.0\nuvicorn>=0.23.0\npydantic>=2.0.0\n"
        elif framework == 'Flask':
            return base + "flask>=3.0.0\ngunicorn>=21.0.0\n"
        elif framework == 'Streamlit':
            return base + "streamlit>=1.28.0\npandas>=2.0.0\n"
        elif framework == 'Gradio':
            return base + "gradio>=4.0.0\n"
        else:
            return base
    
    def _get_python_main(self, framework: str) -> str:
        """Get Python main file based on framework"""
        
        if framework == 'FastAPI':
            return """from fastapi import FastAPI

app = FastAPI(title="Automated Service")

@app.get("/")
async def root():
    return {"message": "Automated service ready"}

@app.get("/health")
async def health():
    return {"status": "healthy"}
"""
        elif framework == 'Flask':
            return """from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def root():
    return jsonify({"message": "Automated service ready"})

@app.route('/health')
def health():
    return jsonify({"status": "healthy"})

if __name__ == '__main__':
    app.run(debug=True)
"""
        else:
            return """def main():
    print("Automated service initialized")

if __name__ == "__main__":
    main()
"""
    
    def _setup_frontend_structure(self, org: str, repo: str, frontend: str):
        """Setup frontend project structure"""
        
        # Create package.json for React/Vue projects
        if frontend in ['React', 'Vue']:
            package_json = self._get_package_json(frontend)
            self._create_file(org, repo, 'frontend/package.json', package_json)
    
    def _get_package_json(self, frontend: str) -> str:
        """Get package.json based on frontend framework"""
        
        if frontend == 'React':
            return """{
  "name": "frontend",
  "version": "0.1.0",
  "private": true,
  "scripts": {
    "dev": "next dev",
    "build": "next build",
    "start": "next start",
    "test": "jest"
  },
  "dependencies": {
    "next": "14.0.0",
    "react": "18.2.0",
    "react-dom": "18.2.0"
  },
  "devDependencies": {
    "@types/react": "18.2.0",
    "jest": "29.0.0"
  }
}
"""
        elif frontend == 'Vue':
            return """{
  "name": "frontend",
  "version": "0.1.0",
  "private": true,
  "scripts": {
    "dev": "nuxt dev",
    "build": "nuxt build",
    "preview": "nuxt preview",
    "test": "vitest"
  },
  "dependencies": {
    "nuxt": "3.8.0",
    "vue": "3.3.0"
  },
  "devDependencies": {
    "vitest": "0.34.0"
  }
}
"""
        return '{}'

def main():
    parser = argparse.ArgumentParser(description='Create and initialize repository')
    parser.add_argument('--service-name', required=True)
    parser.add_argument('--tech-stack', required=True)
    parser.add_argument('--template-type', required=True)
    
    args = parser.parse_args()
    
    github_token = os.environ.get('GITHUB_TOKEN')
    if not github_token:
        print("Error: GITHUB_TOKEN not set", file=sys.stderr)
        sys.exit(1)
    
    try:
        tech_stack = json.loads(args.tech_stack)
        repo_name = f"service-{args.service_name}"
        
        creator = RepositoryCreator(github_token)
        
        # Create repository
        description = f"Automated {args.template_type} service using {tech_stack.get('backend', 'unknown')} stack"
        if creator.create_repository('code-orchestration', repo_name, description):
            # Initialize structure
            creator.initialize_structure('code-orchestration', repo_name, tech_stack)
            print(f"✅ Repository {repo_name} initialized successfully")
        else:
            sys.exit(1)
            
    except Exception as e:
        print(f"Error creating repository: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == '__main__':
    main()