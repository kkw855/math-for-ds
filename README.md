# math-for-ds

파이썬(`uv` + `marimo`)으로 **시뮬레이션 · 밑바닥 NumPy 구현 · 실제 데이터 검증**을 결합해 배우는 Step-by-Step 수학 학습 저장소입니다.

- 전체 커리큘럼 및 진도 체크리스트: [ROADMAP.md](./ROADMAP.md)
- 학습 방식: **하이브리드 모드** (시각화·데이터 로딩·자동 채점은 완성 제공, 핵심 수학 함수 1~2개만 `# TODO` 직접 구현)

## 빠른 시작

```bash
# 1. 의존성 설치 (최초 1회)
uv sync

# 2. Marimo 인터랙티브 노트북 열기 (예: Phase 0-1)
uv run marimo edit notebooks/phase0/step_0_1_notation_and_logs.py
```

## Git 태그 규칙 (스텝 시작 · 완료 스냅샷)

- **네이밍**: `step-<Phase>-<Step>-start` / `step-<Phase>-<Step>-done` (예: `step-0-1-start`, `step-0-1-done`)
- **생성 방식**: 설명이 함께 남는 Annotated Tag (`git tag -a <태그명> -m "<설명>"`)
- **활용**:
  - 스텝별 직접 구현한 코드만 비교: `git diff step-0-1-start..step-0-1-done`
  - 학습 이력 시간순 조회: `git tag --sort=creatordate -n`

## 폴더 구조

```text
math-for-ds/
├── ROADMAP.md          # 전체 커리큘럼 (교과서 목차, 🟢/🟡 난이도, 체크리스트)
├── pyproject.toml      # uv 의존성 관리
├── data/               # 실제 데이터셋 로컬 캐시 (자동 생성)
└── notebooks/
    ├── phase0/         # 기초 (수식 기호·로그/지수, 거리·기하, 경우의 수)
    ├── phase1/         # 선형대수 (벡터, 행렬변환, OLS, SVD·PCA)
    ├── phase2/         # 미·적분과 최적화 (도함수, 자동미분, 그래디언트, SGD/Adam, 적분)
    ├── phase3/         # 확률론과 추론 통계 (베이즈, 분포, CLT·부트스트랩, A/B 검정)
    └── phase4/         # 고급 통계 (MLE/MAP, GLM·GMM, 베이지안·MCMC, 인과추론)
```
