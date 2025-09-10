# 테스트용 서비스 요청 예제

## 예제 1: 인증 API 서비스

```markdown
### Service Name
user-auth

### Service Type
API Service

### Requirements
- JWT 기반 인증
- 사용자 등록 및 로그인
- 비밀번호 재설정
- 소셜 로그인 (Google, GitHub)
- Rate limiting
- 세션 관리

### Technical Preferences
성능이 중요하므로 Go 선호

### Priority
High (Critical path)

### Integration Requirements
- PostgreSQL 데이터베이스
- Redis 캐싱
- SendGrid 이메일 서비스
```

## 예제 2: 데이터 분석 대시보드

```markdown
### Service Name
analytics-dashboard

### Service Type
Admin Dashboard

### Requirements
- 실시간 데이터 시각화
- 사용자 통계 차트
- CSV/Excel 내보내기
- 필터링 및 검색
- 대시보드 커스터마이징

### Technical Preferences
Streamlit을 사용하여 빠른 개발

### Priority
Medium (Important feature)

### Integration Requirements
- 기존 API 서비스
- PostgreSQL 데이터베이스
- S3 파일 저장소
```

## 예제 3: 실시간 채팅 서비스

```markdown
### Service Name
realtime-chat

### Service Type
Real-time Service

### Requirements
- WebSocket 기반 실시간 메시징
- 채팅방 생성/참여
- 메시지 히스토리
- 파일 공유
- 온라인 상태 표시
- 타이핑 인디케이터

### Technical Preferences
Go로 고성능 실시간 처리

### Priority
High (Critical path)

### Integration Requirements
- 인증 서비스
- Redis Pub/Sub
- MongoDB 메시지 저장
```

## 예제 4: 데이터 처리 파이프라인

```markdown
### Service Name
data-processor

### Service Type
Data Processing

### Requirements
- CSV/JSON 파일 읽기
- 데이터 클리닝 및 변환
- 집계 및 통계 계산
- 스케줄링 기능
- 에러 핸들링 및 재시도

### Technical Preferences
Python (pandas, numpy)

### Priority
Medium (Important feature)

### Integration Requirements
- S3 파일 저장소
- PostgreSQL 데이터베이스
- Kafka 메시지 큐
```

## GitHub CLI 명령어 예시

```bash
# 인증 API 서비스 생성
gh issue create \
  --repo code-orchestration/central \
  --title "[Service]: user-auth" \
  --label "service-type,automated" \
  --body-file examples/auth-service.md

# 대시보드 생성
gh issue create \
  --repo code-orchestration/central \
  --title "[Service]: analytics-dashboard" \
  --label "service-type,automated" \
  --body "$(cat examples/dashboard-service.md)"
```

## 테스트 시나리오 실행

1. **서비스 요청**: Central 레포에 위 예제 중 하나로 이슈 생성
2. **자동 생성 확인**: 5-10분 내에 새 레포지토리 생성 확인
3. **기능 개발**: 생성된 레포에서 기능 이슈 생성
4. **자동 PR**: 자동으로 PR 생성 및 리뷰 확인

## 확인 포인트

- [ ] Central 레포지토리에 서비스 요청 이슈 생성됨
- [ ] 아키텍트 페르소나가 기술 스택 선택
- [ ] 새 서비스 레포지토리 생성됨
- [ ] GitHub Actions 워크플로우 설정됨
- [ ] 초기 이슈들이 생성됨
- [ ] 기능 이슈 생성 시 자동 개발 시작
- [ ] PR 자동 생성 및 리뷰
- [ ] 테스트 통과 시 자동 머지