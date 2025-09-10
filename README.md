# 🤖 Code Orchestration Central Hub

> **Super Claude 기반 완전 자동화 개발 파이프라인**

이 시스템은 GitHub Issues를 통해 서비스를 요청하면 자동으로:
1. 🏗️ 아키텍트 페르소나가 최적의 기술 스택을 선택
2. 📦 새로운 레포지토리를 생성하고 구조를 설정
3. 🔧 개발자 페르소나가 기능을 구현
4. ✅ QA 페르소나가 코드를 검토하고 테스트
5. 🚀 자동으로 배포 준비 완료

## 📋 시스템 구조

```
code-orchestration/
├── central/                 # 오케스트레이션 허브 (현재 레포)
│   ├── .github/
│   │   ├── workflows/       # 자동화 워크플로우
│   │   └── ISSUE_TEMPLATE/  # 서비스 요청 템플릿
│   ├── scripts/             # 오케스트레이션 스크립트
│   └── templates/           # 서비스 템플릿
│
└── service-*/               # 자동 생성되는 서비스들
    ├── .github/workflows/   # 서비스별 CI/CD
    ├── src/                 # 소스 코드
    └── tests/               # 테스트 코드
```

## 🚀 빠른 시작

### 1. 초기 설정

#### GitHub Organization 생성
```bash
# code-orchestration 조직 생성 (GitHub UI에서)
# 또는 GitHub CLI 사용:
gh org create code-orchestration
```

#### 중앙 레포지토리 설정
```bash
# 이 레포지토리를 GitHub에 푸시
cd code-orchestration/central
git init
git add .
git commit -m "Initial setup"
git remote add origin https://github.com/code-orchestration/central.git
git push -u origin main
```

#### Secrets 설정

GitHub Organization Settings > Secrets에서 다음 설정:

- `ANTHROPIC_API_KEY`: Claude API 키
- `GITHUB_TOKEN`: GitHub Personal Access Token (repo, workflow 권한)

### 2. 서비스 생성

#### 방법 1: GitHub UI 사용
1. [Issues](https://github.com/code-orchestration/central/issues) 탭 클릭
2. "New Issue" 클릭
3. "Service Request" 템플릿 선택
4. 폼 작성 후 제출

#### 방법 2: GitHub CLI 사용
```bash
gh issue create \
  --repo code-orchestration/central \
  --title "[Service]: user-auth" \
  --label "service-type,automated" \
  --body "Service Name: user-auth
Service Type: API Service
Requirements:
- JWT authentication
- User registration
- Password reset
- Rate limiting"
```

## 🎯 지원되는 서비스 타입

| 서비스 타입 | 선호 기술 스택 | 용도 |
|------------|---------------|------|
| **API Service** | Go (Gin) / Python (FastAPI) | RESTful API, 마이크로서비스 |
| **Web Application** | React (Next.js) / Vue (Nuxt) | 웹 프론트엔드 |
| **Data Processing** | Python (pandas, numpy) | 데이터 분석, ETL |
| **Real-time Service** | Go (gorilla/websocket) | WebSocket, 실시간 통신 |
| **Admin Dashboard** | Python (Streamlit/Gradio) | 관리자 대시보드 |
| **Microservice** | Go (Echo) / Python (Flask) | 경량 서비스 |
| **CLI Tool** | Go (cobra) / Python (click) | 커맨드라인 도구 |
| **Library/Package** | Go / Python | 재사용 가능한 라이브러리 |

## 🔄 자동화 워크플로우

### 1️⃣ 서비스 요청 → 레포지토리 생성

```mermaid
graph LR
    A[Service Request Issue] --> B[Parse Requirements]
    B --> C[Architect Analysis]
    C --> D[Select Tech Stack]
    D --> E[Create Repository]
    E --> F[Setup Workflows]
    F --> G[Create Initial Issues]
```

### 2️⃣ 이슈 → 자동 개발

```mermaid
graph LR
    A[Feature Issue] --> B[Developer Bot]
    B --> C[Generate Code]
    C --> D[Write Tests]
    D --> E[Create PR]
```

### 3️⃣ PR → 자동 리뷰 및 머지

```mermaid
graph LR
    A[Pull Request] --> B[Run Tests]
    B --> C[QA Review]
    C --> D{Pass?}
    D -->|Yes| E[Auto-merge]
    D -->|No| F[Request Changes]
```

## 📁 프로젝트 구조

### Central Hub 구조
```
.
├── .github/
│   ├── workflows/
│   │   └── service-orchestration.yml    # 메인 오케스트레이션
│   └── ISSUE_TEMPLATE/
│       └── service-request.yml          # 서비스 요청 폼
│
├── scripts/
│   ├── parse_service_request.py         # 이슈 파싱
│   ├── architect_orchestrator.py        # 기술 스택 선택
│   ├── create_repository.py             # 레포 생성
│   ├── setup_service_workflows.py       # 워크플로우 설정
│   └── create_initial_issues.py         # 초기 이슈 생성
│
├── templates/
│   ├── go/                              # Go 서비스 템플릿
│   ├── python/                          # Python 서비스 템플릿
│   ├── react/                           # React 앱 템플릿
│   └── vue/                             # Vue 앱 템플릿
│
└── README.md                             # 이 문서
```

### 생성되는 서비스 구조 (예시)
```
service-user-auth/
├── .github/
│   └── workflows/
│       ├── feature-development.yml      # 자동 개발
│       ├── pr-review.yml                # 자동 리뷰
│       └── ci-cd.yml                    # CI/CD
│
├── src/                                 # 소스 코드
│   └── main.py                          # 또는 main.go
│
├── tests/                               # 테스트 코드
│   └── test_main.py
│
├── requirements.txt                     # Python 의존성
├── go.mod                               # 또는 Go 모듈
├── Dockerfile                           # 컨테이너화
└── README.md                            # 서비스 문서
```

## 🧪 테스트 시나리오

### 시나리오 1: API 서비스 생성

```bash
# 1. 서비스 요청 이슈 생성
gh issue create \
  --repo code-orchestration/central \
  --title "[Service]: payment-api" \
  --label "service-type" \
  --body "Service Type: API Service
Requirements: Payment processing with Stripe"

# 2. 자동으로 생성되는 것들 확인
# - service-payment-api 레포지토리
# - Go + Gin 스택 (성능 우선)
# - 5-10개의 초기 이슈

# 3. 기능 이슈 생성 (생성된 레포에서)
gh issue create \
  --repo code-orchestration/service-payment-api \
  --title "Add Stripe webhook handler" \
  --label "feature"

# 4. 자동으로 PR 생성 및 머지 확인
```

### 시나리오 2: 관리자 대시보드 생성

```bash
# Streamlit 기반 대시보드 요청
gh issue create \
  --repo code-orchestration/central \
  --title "[Service]: admin-dashboard" \
  --label "service-type" \
  --body "Service Type: Admin Dashboard
Requirements: User management UI"
```

## 🔧 고급 설정

### 커스텀 템플릿 추가

1. `templates/` 디렉토리에 새 템플릿 추가
2. `architect_orchestrator.py`에 선택 로직 추가
3. `create_repository.py`에 초기화 로직 추가

### 워크플로우 커스터마이징

각 서비스의 `.github/workflows/`를 수정하여:
- 배포 단계 추가
- 특정 테스트 도구 사용
- 알림 설정

## 🤝 기여 방법

1. Fork this repository
2. Create your feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

## 📜 라이선스

MIT License

## 🙋 지원

문제가 있으시면 [Issues](https://github.com/code-orchestration/central/issues)에 등록해주세요.

---

**Built with ❤️ using Super Claude and Claude Code**