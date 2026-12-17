# 파이썬 개발자를 위한 Step-by-Step 수학 코스 (기초 → 선형대수 · 미적분 · 고급 통계)

> [!TIP]
> **학습 원칙: 3단 하이브리드 루프**
> 모든 스텝은 **① 합성 데이터 시뮬레이션 / 시각화**(정답을 아는 상태에서 단위 테스트처럼 직관 확보) → **② 순수 Python / NumPy 밑바닥 구현**(API 호출이 아닌 원리 체득) → **③ 실제 데이터셋 적용 & 라이브러리 교차 검증**(`np.allclose`) 순서로 진행합니다.
>
> **난이도 표시**: 🟢 이해하고 넘어갈 것(면접·실무에서 말로 설명할 수준) / 🟡 옵시디언에 노트만 남기고 스킵해도 진행이 막히지 않는 심화 이론.

---

## 🗺️ 전체 커리큘럼 의존성 지도

```mermaid
flowchart TD
    P0["Phase 0: 수학 기초 · 코드 번역 (3 Steps)"]
    P1["Phase 1: 선형대수 (4 Steps)"]
    P2["Phase 2: 미·적분과 최적화 (5 Steps)"]
    P3["Phase 3: 확률론 · 추론 통계 (4 Steps)"]
    P4["Phase 4: 고급 통계 (4+1 Steps)"]

    P0 --> P1
    P0 --> P2
    P0 --> P3
    P1 -->|"벡터 · 행렬 · 사영"| P2
    P1 -->|"공분산 · 고유값 · SVD"| P4
    P2 -->|"적분 → PDF/기댓값"| P3
    P2 -->|"최적화 → MLE/MAP"| P4
    P3 -->|"분포 · 검정 · 부트스트랩"| P4
```

---

## 📚 교과서 목차 (Obsidian 노트 인덱스)

> 아래 이론 명칭은 교과서·검색 표준 명칭(한글 + 영문)으로 정리했습니다. 그대로 옵시디언 노트 제목으로 쓸 수 있습니다.

- **Phase 0. 기초 (Foundations)**
  - 🟢 `📐 기초 대수 › 수식 기호와 함수의 코드화 (Mathematical Notation & Functions)` *(선수: 없음)*
  - 🟢 `📐 기초 기하 › 좌표계·거리·삼각함수 (Coordinate Geometry, Distance & Trigonometry)` *(선수: 기초 대수)*
  - 🟢 `📐 이산수학 › 경우의 수와 기초 확률 (Combinatorics & Basic Probability)` *(선수: 기초 대수)*
- **Phase 1. 선형대수 (Linear Algebra)**
  - 🟢 `📐 선형대수 › 벡터 공간과 내적 (Vector Spaces, Norms & Dot Product)` *(선수: 기초 기하)*
  - 🟢 `📐 선형대수 › 행렬과 선형변환 (Matrices, Linear Transformations & Determinants)` *(선수: 벡터 공간)*
  - 🟢 `📐 선형대수 › 랭크·사영과 최소제곱법 (Rank, Projection & Ordinary Least Squares)` *(선수: 행렬과 선형변환)*
  - 🟢 `📐 선형대수 › 고유값 분해·특이값 분해와 PCA (Eigendecomposition, SVD & PCA)` *(선수: 랭크·사영)* / 🟡 스펙트럼 정리·유사역행렬 증명
- **Phase 2. 미·적분과 최적화 (Calculus & Optimization)**
  - 🟢 `📐 미분학 › 극한과 도함수 (Limits, Derivatives & Numerical Differentiation)` *(선수: 기초 대수)*
  - 🟢 `📐 미분학 › 연쇄법칙과 자동미분 (Chain Rule & Automatic Differentiation)` *(선수: 극한과 도함수)*
  - 🟢 `📐 다변수 미적분 › 편미분과 그래디언트 (Partial Derivatives & Gradient)` *(선수: 벡터 공간, 연쇄법칙)* / 🟡 `📐 다변수 미적분 › 야코비안과 헤시안 (Jacobian & Hessian)`
  - 🟢 `📐 최적화 이론 › 경사하강법과 정규화 기하학 (Gradient Descent, Convexity & Regularization)` *(선수: 편미분·그래디언트, 최소제곱법)* / 🟡 `📐 최적화 이론 › 라그랑주 승수법과 KKT 조건 (Lagrange Multipliers & KKT Conditions)`
  - 🟢 `📐 적분학 › 정적분·수치적분과 기댓값 (Definite Integrals, Numerical Integration & Expectation)` *(선수: 극한과 도함수, 기초 확률)*
- **Phase 3. 확률론과 추론 통계 (Probability & Inferential Statistics)**
  - 🟢 `📐 확률론 › 조건부 확률과 베이즈 정리 (Conditional Probability, Bayes' Theorem & Moments)` *(선수: 기초 확률, 적분학)*
  - 🟢 `📐 확률론 › 핵심 확률분포 패밀리 (Probability Distributions)` *(선수: 조건부 확률)* / 🟡 적률생성함수(MGF)·디리클레 분포
  - 🟢 `📐 수리통계 › 대수의 법칙·중심극한정리와 부트스트랩 (LLN, CLT & Bootstrap)` *(선수: 확률분포)*
  - 🟢 `📐 추론통계 › 가설검정·검정력과 다중검정 (Hypothesis Testing, Statistical Power & Multiple Testing)` *(선수: CLT·부트스트랩)*
- **Phase 4. 고급 통계 (Advanced Statistics)**
  - 🟢 `📐 수리통계·정보이론 › 최대가능도추정·MAP와 정보이론 (MLE, MAP, Entropy & KL Divergence)` *(선수: 최적화 이론, 확률분포)* / 🟡 피셔 정보량·크라메르-라오 하한(CRLB)
  - 🟢 `📐 고급 통계 › 일반화 선형 모델과 혼합 모델 (GLM, Multivariate Normal, GMM & EM Algorithm)` *(선수: SVD·PCA, MLE)* / 🟡 EM 알고리즘 ELBO 증명·지수족
  - 🟢 `📐 베이지안 통계 › 베이지안 추론과 MCMC (Bayesian Inference, Conjugate Priors & MCMC)` *(선수: 베이즈 정리, MLE·MAP)* / 🟡 HMC/NUTS 이론·변분추론(VI)
  - 🟢 `📐 인과추론 › 관측 데이터의 인과 효과 추정 (Causal Inference: DAG, PSM, DiD & IV)` *(선수: 가설검정, GLM)* / 🟡 도구변수(IV)·이중강건추정(DR)
  - 🟡 *(선택 트랙 A)* `📐 시계열 통계 › 정상성·자기상관과 ARIMA·칼만 필터 (Time Series: Stationarity, ACF/PACF, ARIMA & Kalman Filter)`
  - 🟡 *(선택 트랙 B)* `📐 생존 분석 › 중도절단 데이터와 위험모형 (Survival Analysis: Kaplan-Meier & Cox Proportional Hazards)`

---

## 🛠️ 권장 파이썬 개발 환경

| 용도 | 추천 도구 | 선택 이유 |
| :--- | :--- | :--- |
| 패키지·가상환경 | `uv` | 빠르고 재현 가능한 의존성 관리 (`uv init`, `uv add`) |
| 인터랙티브 노트북 | **Marimo** 또는 **JupyterLab** | Marimo는 슬라이더로 파라미터($\theta$, 학습률, 표본 수)를 움직이면 수식 그래프가 즉시 반응해 수학 직관에 최적 |
| 핵심 수치·시각화 | `numpy`, `matplotlib`, `scipy` | 밑바닥 구현(`numpy`)과 정답 교차 검증(`scipy`) |
| 데이터·통계 모델링 | `pandas` (또는 `polars`), `statsmodels`, `scikit-learn` | 실제 데이터 핸들링, 회귀·GLM·검정 검증 |
| Phase 4 베이지안 | `pymc` (또는 `numpyro`) | MCMC 직접 구현 이후 실무용 베이지안 모델링 |

---

## Phase 0. 수학 기초 & 파이썬 코드 번역 체력

> **목표**: 수학 기호에 대한 막연한 공포를 없애고, 모든 수식을 "타입이 있는 함수와 루프"로 읽는 감각을 만듭니다.

### Step 0-1. 🟢 `📐 기초 대수 › 수식 기호와 함수의 코드화 (Mathematical Notation & Functions)`
- **선수 지식**: 없음
- **핵심 개념**: $\sum$(합) = `sum()`, $\prod$(곱) = `math.prod()`, $\arg\max$ = `np.argmax()`, 지수($e^x$)·로그($\ln x$)의 역할(곱셈→덧셈 변환, 스케일 압축, 수치 안정성), 시그모이드·소프트맥스 함수.
- **실제 숫자 직관**: 확률 `0.1`을 500번 곱하면 $10^{-500}$이 되어 `float64`에서 `0.0`으로 언더플로가 발생합니다. 반면 로그를 취하면 $500 \times \ln(0.1) \approx -1151.29$로 안전하게 덧셈 계산할 수 있습니다.
- **파이썬 코딩 미션**:
  - [x] 수식 ↔ 파이썬 1:1 번역 치트시트 작성
  - [x] `float64` 언더플로·오버플로 재현 및 Log-Sum-Exp 트릭·안정적 Softmax 직접 구현 (`scipy.special`과 비교)
- **실제 데이터 적용**: E-commerce 주문 금액(또는 온라인 리테일 매출) 데이터에 원본 히스토그램 vs $\log(1+x)$ 변환 후 분포 비교.

### Step 0-2. 🟢 `📐 기초 기하 › 좌표계·거리·삼각함수 (Coordinate Geometry, Distance & Trigonometry)`
- **선수 지식**: Step 0-1
- **핵심 개념**: 직교좌표계, 피타고라스 정리 → 유클리드(L2)·맨해튼(L1) 거리, 라디안과 $\sin$/$\cos$, 각도와 방향 유사성.
- **실제 숫자 직관**: 유저 A = `(10, 20)`, 유저 B = `(100, 200)`의 유클리드 거리는 $\sqrt{90^2 + 180^2} \approx 201.2$로 멀지만, 원점에서 이루는 각도는 $0^\circ$ ($\cos 0^\circ = 1.0$)이므로 소비 비중(취향 방향)은 100% 같습니다.
- **파이썬 코딩 미션**:
  - [ ] L1, L2, 코사인 거리 함수 직접 구현 후 단위원(거리 = 1인 등고선) 시각화
  - [ ] 순수 파이썬으로 간단한 k-NN(최근접 이웃) 검색기 구현
- **실제 데이터 적용**: **California Housing** 데이터셋에서 위도·경도·소득 기준으로 가장 유사한 동네 찾기 (스케일링 전후 차이 체험).

### Step 0-3. 🟢 `📐 이산수학 › 경우의 수와 기초 확률 (Combinatorics & Basic Probability)`
- **선수 지식**: Step 0-1
- **핵심 개념**: 순열($nPr$)·조합($nCr$), 집합 연산(합·교·여집합), 확률 공리, 독립 사건 vs 상호 배반 사건.
- **실제 숫자 직관**: 생일 역설 — 365일 중 **23명**만 모여도 생일이 겹칠 확률이 50.7%입니다. 개발로 옮기면 32비트 해시($2^{32} \approx 42.9\text{억}$)는 약 **77,000개** 키만 넣어도 해시 충돌 확률이 50%를 넘습니다.
- **파이썬 코딩 미션**:
  - [ ] 생일 역설·해시 충돌 확률을 해석적 수식과 10,000회 몬테카를로 시뮬레이션으로 동시 검증
  - [ ] 몬티 홀(Monty Hall) 문제 100,000회 시뮬레이션으로 직관 vs 확률 차이 확인

---

## Phase 1. 선형대수 (Linear Algebra)

> **목표**: 데이터를 "벡터 공간의 점"으로, 모델과 변환을 "행렬 연산"으로 보는 기하학적 눈을 뜹니다. *(표 데이터뿐 아니라 2D 기하·이미지를 적극 활용합니다.)*

### Step 1-1. 🟢 `📐 선형대수 › 벡터 공간과 내적 (Vector Spaces, Norms & Dot Product)`
- **선수 지식**: Step 0-2
- **핵심 개념**: 벡터 덧셈·스칼라배·선형결합, L1/L2 노름(Norm), 내적(Dot Product)의 대수적·기하학적 의미($a \cdot b = \|a\|\|b\|\cos\theta$), 직교성(Orthogonality).
- **실제 숫자 직관**: 300차원 임베딩 벡터 10만 개와 쿼리 벡터 1개의 유사도를 구할 때, 파이썬 `for` 루프는 수백 ms 걸리지만 정규화 후 NumPy 행렬-벡터 곱(`X @ q`) 한 줄은 수 ms 안에 끝납니다.
- **파이썬 코딩 미션**:
  - [ ] `for` 루프 vs NumPy 벡터화(`@`) 연산 속도 벤치마크 측정
  - [ ] 단위벡터 정규화 후 내적 기반 유사도 검색 엔진 구현
- **실제 데이터 적용**: **MovieLens** 영화-태그/평점 벡터로 "특정 영화와 취향 방향이 가장 비슷한 영화 Top-10" 추출.

### Step 1-2. 🟢 `📐 선형대수 › 행렬과 선형변환 (Matrices, Linear Transformations & Determinants)`
- **선수 지식**: Step 1-1
- **핵심 개념**: 행렬 = 공간 변환 함수, 행렬곱 = 변환의 합성(교환법칙 불성립), 전치($A^T$), 역행렬($A^{-1}$), 행렬식($\det A$ = 면적/부피 배율).
- **실제 숫자 직관**: $\det(A) = 2$이면 변환 후 도형 넓이가 2배가 됩니다. $\det(A) = 0$이면 2D 평면이 1D 직선으로 납작하게 찌그러져 정보가 영구 소실되므로, 원래대로 되돌리는 역행렬 $A^{-1}$이 존재할 수 없습니다.
- **파이썬 코딩 미션**:
  - [ ] 2D 격자(Grid)에 회전·확대·전단(Shear)·특이(Singular) 행렬을 적용해 공간이 변형되는 모습을 Matplotlib으로 시각화
  - [ ] 2×2, 3×3 행렬곱 순수 파이썬 구현 후 `np.matmul`과 교차 검증

### Step 1-3. 🟢 `📐 선형대수 › 랭크·사영과 최소제곱법 (Rank, Projection & Ordinary Least Squares)`
- **선수 지식**: Step 1-2
- **핵심 개념**: 선형독립, 기저(Basis), 열공간(Column Space), 랭크(Rank), 직교 사영(Orthogonal Projection), 정규방정식 $\hat{\beta} = (X^T X)^{-1} X^T y$.
- **실제 숫자 직관**: 피처에 `온도(°C)`와 `온도(°F)`를 동시에 넣으면 두 컬럼이 선형종속(Rank 부족)이 되어 $\det(X^T X) = 0$이 됩니다. 즉 **다중공선성(Multicollinearity)** 때문에 역행렬이 폭발하며, 대각선에 작은 값 $\lambda I$를 더해 살리는 것이 바로 **Ridge 회귀**입니다.
- **파이썬 코딩 미션**:
  - [ ] `sklearn` 없이 정규방정식으로 다중선형회귀 밑바닥 구현
  - [ ] 중복 피처를 일부러 추가해 `LinAlgError`/수치 폭발 재현 → Ridge($+\lambda I$)로 복구 확인
- **실제 데이터 적용**: **Ames Housing** (또는 California Housing) 실제 주택 가격 예측 및 `sklearn.linear_model.LinearRegression` 계수와 소수점 6자리 비교.

### Step 1-4. 🟢 `📐 선형대수 › 고유값 분해·특이값 분해와 PCA (Eigendecomposition, SVD & PCA)`
- **선수 지식**: Step 1-3 *(🟡 심화 스킵 가능: 대칭행렬의 스펙트럼 정리 증명, Moore-Penrose 유사역행렬 유도)*
- **핵심 개념**: 고유벡터($Av = \lambda v$: 변환 후에도 방향이 유지되는 고유 축), 공분산 행렬의 고유분해 = 주성분분석(PCA), 임의 직사각 행렬의 SVD($A = U\Sigma V^T$)와 저랭크 근사(Low-Rank Approximation).
- **실제 숫자 직관**: `1000 × 1000` 흑백 사진(숫자 100만 개)을 SVD 분해해 상위 특이값 $k=50$개만 유지하면 필요한 숫자는 $50 \times (1000 + 1000 + 1) \approx 10\text{만}$개(저장량 10%)로 줄어들지만, 시각적 정보 대부분이 보존됩니다.
- **파이썬 코딩 미션**:
  - [ ] **이미지 압축기**: 본인 사진 1장을 불러와 $k = 5, 20, 50, 100$별 SVD 압축 결과와 용량 절감률 시각화
  - [ ] `np.linalg.svd`만으로 PCA를 직접 구현하고 `sklearn.decomposition.PCA`와 교차 검증
- **실제 데이터 적용**: ① **MovieLens** 사용자×영화 평점 행렬의 저랭크 분해(추천 시스템 기초) ② 고차원 테이블 데이터(예: UCI Wine / MNIST 일부) 2D PCA 투영 시각화.

---

## Phase 2. 미·적분과 최적화 (Calculus & Optimization)

> **목표**: 머신러닝과 통계 추정이 "오차를 어떻게 줄여나가는지(미분·최적화)"와 "연속 확률을 어떻게 계산하는지(적분)"를 코드로 체득합니다.

### Step 2-1. 🟢 `📐 미분학 › 극한과 도함수 (Limits, Derivatives & Numerical Differentiation)`
- **선수 지식**: Step 0-1
- **핵심 개념**: 극한, 순간변화율(접선의 기울기), 주요 도함수 규칙(다항·지수·로그), 전방차분 vs 중앙차분 수치미분과 부동소수점 반올림 오차.
- **실제 숫자 직관**: 수치미분 간격 $h = 10^{-1}$이면 절단 오차가 크고, $h = 10^{-16}$이면 `float64` 유효숫자 소실(Catastrophic Cancellation)로 기울기가 `0`으로 붕괴합니다. 중앙차분 기준 최적 구간은 $h \approx 10^{-5} \sim 10^{-7}$입니다.
- **파이썬 코딩 미션**:
  - [ ] 해석적 도함수 vs 전방·중앙차분 수치미분의 $h$별 로그-로그 오차 곡선(V자 형태) 플로팅
- **실제 데이터 적용**: **NYC Yellow Taxi** 시간대별 탑승 건수 시계열의 1차 차분(수요 급증 구간)과 2차 차분(변곡점) 탐지.

### Step 2-2. 🟢 `📐 미분학 › 연쇄법칙과 자동미분 (Chain Rule & Automatic Differentiation)`
- **선수 지식**: Step 2-1
- **핵심 개념**: 합성함수 미분 $\frac{dy}{dx} = \frac{dy}{du}\frac{du}{dx}$, 계산 그래프(Computational Graph), 순전파(Forward)와 역전파(Backpropagation).
- **실제 숫자 직관**: $y = (3x + 2)^2$에서 $x=1$을 `0.01` 늘리면 내부 $u = 3x+2 = 5$가 `0.03` 증가하고, 바깥 $u^2$이 $2u = 10$배 증폭시켜 최종 $y$는 $3 \times 10 \times 0.01 = 0.30$ 증가합니다.
- **파이썬 코딩 미션**:
  - [ ] **미니 PyTorch(Autograd) 엔진 만들기**: 순수 파이썬 50줄 내외(`Value` 클래스 + `+`, `*`, `**`, `relu`, `backward()`)로 스칼라 자동미분 구현 (Karpathy `micrograd` 스타일)
  - [ ] 직접 만든 Autograd로 2차 방정식 근사 및 소규모 XOR 분류기 학습 검증

### Step 2-3. 🟢 `📐 다변수 미적분 › 편미분과 그래디언트 (Partial Derivatives & Gradient)`
- **선수 지식**: Step 1-1, Step 2-2 *(🟡 심화: `📐 다변수 미적분 › 야코비안과 헤시안 (Jacobian & Hessian)` — 2차 미분 곡률과 안장점 판정)*
- **핵심 개념**: 편미분($\partial f / \partial x_i$), 그래디언트 벡터($\nabla f$: 함수값이 가장 가파르게 증가하는 방향), 등고선과의 직교성, (🟡 야코비안 행렬, 헤시안 행렬과 고유값 부호).
- **실제 숫자 직관**: 손실 함수 $L(w_1, w_2) = w_1^2 + 10 w_2^2$는 $w_2$ 방향 곡률이 10배 가파릅니다(조건수 = 10). 학습률을 조금만 크게 잡아도 $w_2$ 축에서 지그재그 진동하며 발산합니다.
- **파이썬 코딩 미션**:
  - [ ] 2변수 함수 등고선 위에 그래디언트 화살표(`plt.quiver`)와 경사하강법 이동 궤적 시각화
  - [ ] 피처 스케일링(표준화) 전후 손실 지형이 타원 → 원형으로 바뀌며 수렴이 빨라지는 현상 시각화

### Step 2-4. 🟢 `📐 최적화 이론 › 경사하강법과 정규화 기하학 (Gradient Descent, Convexity & Regularization)`
- **선수 지식**: Step 1-3, Step 2-3 *(🟡 심화: `📐 최적화 이론 › 라그랑주 승수법과 KKT 조건 (Lagrange Multipliers & KKT Conditions)`)*
- **핵심 개념**: 볼록 함수(Convexity → 전역 최적해 보장), Batch GD vs Mini-batch SGD vs Momentum vs Adam, 제약 최적화 직관($\nabla f = \lambda \nabla g$) → L1(마름모, 희소해) vs L2(원, 가중치 축소) 정규화의 기하학적 차이.
- **실제 숫자 직관**: 100만 행 데이터에서 Batch GD는 1회 업데이트에 100만 행을 모두 읽지만, 미니배치 크기 256의 SGD는 약 **3,900배 적은 연산**으로 첫 업데이트를 수행하며 노이즈 덕분에 얕은 지역 최솟값 탈출에도 유리합니다.
- **파이썬 코딩 미션**:
  - [ ] Batch GD, SGD, Momentum, Adam을 NumPy로 직접 구현해 동일 손실 지형 위 수렴 궤적·속도 비교
  - [ ] L1(Lasso) 마름모 제약과 L2(Ridge) 원형 제약이 타원 등고선과 만나는 접점 시각화
- **실제 데이터 적용**: Phase 1의 **주택 가격 데이터**에 정규방정식 대신 직접 만든 Adam/SGD로 회귀 학습 후 계수 일치 여부 검증.

### Step 2-5. 🟢 `📐 적분학 › 정적분·수치적분과 기댓값 (Definite Integrals, Numerical Integration & Expectation)`
- **선수 지식**: Step 2-1, Step 0-3
- **핵심 개념**: 리만 합(Riemann Sum), 미적분학의 기본정리, 사다리꼴/심슨/몬테카를로 적분, 연속 확률밀도함수(PDF)의 면적 = 누적분포함수(CDF), 기댓값 $E[X] = \int x f(x)dx$.
- **실제 숫자 직관**: 10차원 적분을 각 축 10칸 격자로 나누면 $10^{10}$(100억)번 평가가 필요하지만(차원의 저주), **몬테카를로 적분**은 차원과 무관하게 오차가 $O(1/\sqrt{N})$으로 감소해 $N = 10{,}000$샘플만으로 약 1% 수준 오차에 도달합니다.
- **파이썬 코딩 미션**:
  - [ ] 리만 합·사다리꼴·몬테카를로 적분 직접 구현 및 수렴 속도($N$ 증가에 따른 오차 그래프) 비교
  - [ ] 표준정규 PDF를 직접 수치적분해 $P(-1.96 \le Z \le 1.96) \approx 0.95$ 계산 후 `scipy.stats.norm.cdf`와 검증

---

## Phase 3. 확률론과 추론 통계 (Probability & Inferential Statistics)

> **목표**: 현실 데이터의 불확실성과 노이즈를 정량화하고, "우연인지 진짜 효과인지"를 통계적으로 판별하는 핵심 체계를 완성합니다.

### Step 3-1. 🟢 `📐 확률론 › 조건부 확률과 베이즈 정리 (Conditional Probability, Bayes' Theorem & Moments)`
- **선수 지식**: Step 0-3, Step 2-5
- **핵심 개념**: 조건부 확률 $P(A|B)$, 전확률 법칙, 베이즈 정리, 기댓값·분산·공분산·피어슨 상관계수(비선형 관계를 놓치는 함정: 앤스콤 콰르텟).
- **실제 숫자 직관**: 유병률(또는 결제 사기율)이 **0.1%**이고 정확도 99%(민감도 99%, 특이도 99%)인 탐지기가 경보를 울렸을 때, 실제 사기일 확률은 99%가 아니라 **약 9.0%**에 불과합니다(기저율 오류).
- **파이썬 코딩 미션**:
  - [ ] 기저율(사전확률) 변화에 따른 사후확률 곡선 시각화
  - [ ] 앤스콤 콰르텟(평균·분산·상관계수가 모두 같지만 그래프는 완전히 다른 4개 데이터) 생성·확인
- **실제 데이터 적용**: 실제 **스팸 메일(UCI SMS Spam)** 또는 **신용카드 사기 탐지** 데이터로 나이브 베이즈 분류기 밑바닥 구현 및 Precision-Recall 분석.

### Step 3-2. 🟢 `📐 확률론 › 핵심 확률분포 패밀리 (Probability Distributions)`
- **선수 지식**: Step 3-1 *(🟡 심화 스킵 가능: 적률생성함수 MGF, 감마·디리클레 분포 수식 유도)*
- **핵심 개념**: 데이터 생성 스토리별 분포 매핑 — 클릭/전환(베르누이·이항), 단위 시간당 트래픽 건수(포아송), 도착 간격(지수), 오차·측정값(정규), 매출·체류시간(로그정규·파레토), 확률에 대한 분포(베타), 표본통계량 분포($t, \chi^2, F$).
- **실제 숫자 직관**: 초당 평균 요청 5건($\lambda=5$)인 포아송 트래픽에서 특정 1초에 10건 이상 몰릴 확률은 약 **3.2%**, 12건 이상은 약 **0.55%**입니다. 평균만 보고 용량을 설계하면 매 분마다 타임아웃이 터집니다.
- **파이썬 코딩 미션**:
  - [ ] 각 분포의 파라미터 변화에 따른 PMF/PDF 인터랙티브 탐색 + Q-Q Plot 직접 구현
- **실제 데이터 적용**: **NYC Yellow Taxi** 분당 호출 건수(포아송 vs 음이항 과산포 확인)와 요금 데이터(정규 vs 로그정규)에 분포 피팅 및 적합도 검정.

### Step 3-3. 🟢 `📐 수리통계 › 대수의 법칙·중심극한정리와 부트스트랩 (LLN, CLT & Bootstrap)`
- **선수 지식**: Step 3-2
- **핵심 개념**: 표집분포(Sampling Distribution), 표준오차($SE = \sigma / \sqrt{n}$), 대수의 법칙(LLN), 중심극한정리(CLT)의 작동 조건과 한계(두꺼운 꼬리), 비모수 부트스트랩(Bootstrap).
- **실제 숫자 직관**: 표본평균의 표준오차를 절반으로 줄이려면 표본 수는 2배가 아니라 **4배** 필요합니다($\sqrt{4} = 2$). 또한 극단 고래 유저가 있는 파레토 매출 분포에서는 $n=30$으로도 CLT 정규근사가 심하게 치우칩니다.
- **파이썬 코딩 미션**:
  - [ ] 몬테카를로 시뮬레이션으로 "95% 신뢰구간 = 100번 실험하면 약 95번 모수를 포함" 직접 눈으로 확인
  - [ ] 지수·파레토 분포에서 $n=5, 30, 500$일 때 표본평균 분포의 정규성 수렴 속도 실험
- **실제 데이터 적용**: 실제 **E-commerce 매출 데이터**에서 공식이 없는 통계량(중앙값·95번째 백분위수 매출)의 95% 신뢰구간을 10,000회 부트스트랩으로 산출.

### Step 3-4. 🟢 `📐 추론통계 › 가설검정·검정력과 다중검정 (Hypothesis Testing, Statistical Power & Multiple Testing)`
- **선수 지식**: Step 3-3
- **핵심 개념**: 귀무·대립가설, $p$-value의 정확한 정의(귀무가설 참일 때 균등분포 $U(0,1)$!), 1종($\alpha$)·2종($\beta$) 오류, 검정력($1-\beta$)과 MDE 기반 표본 크기 산정, $t$-검정·$\chi^2$ 검정·Mann-Whitney U, 다중검정 보정(Bonferroni, Benjamini-Hochberg FDR), 순차검정(Peeking) 함정.
- **실제 숫자 직관**: 기준 전환율 5.0% → 5.5%(상대 +10% 개선, MDE = 0.5%p)를 유의수준 5%, 검정력 80%로 탐지하려면 그룹당 약 **31,200명**(총 62,400명)이 필요합니다. 또 차이가 0%인 A/B 테스트를 매일 들여다보며 $p<0.05$일 때 조기 종료(Peeking)하면 거짓 양성률이 5%가 아닌 **25~30%+**로 폭증합니다.
- **파이썬 코딩 미션**:
  - [ ] A/B 테스트 Peeking 거짓 양성 폭증 시뮬레이션 + 귀무가설 참일 때 $p$-value 히스토그램이 평평한 균등분포임을 확인
  - [ ] 20개 지표를 동시 검정할 때 Bonferroni vs Benjamini-Hochberg FDR 보정 직접 구현
- **실제 데이터 적용**: 실제 모바일 게임 A/B 테스트 데이터셋(**Cookie Cats** 리텐션 데이터)으로 실험 검증 → 검정력 분석 → 부트스트랩 & 카이제곱/Z-검정 완주.

---

## Phase 4. 고급 통계 (Advanced Statistics)

> **목표**: Phase 1(선형대수) · Phase 2(미적분·최적화) · Phase 3(확률·통계)가 하나로 합쳐지는 지점입니다. 현업 데이터 사이언스·ML 모델링의 이론적 뼈대를 완성합니다.

### Step 4-1. 🟢 `📐 수리통계·정보이론 › 최대가능도추정·MAP와 정보이론 (MLE, MAP, Entropy & KL Divergence)`
- **선수 지식**: Step 2-4, Step 3-2 *(🟡 심화 스킵 가능: 피셔 정보량 Fisher Information, 크라메르-라오 하한 CRLB)*
- **핵심 개념**: 가능도(Likelihood) vs 확률, 로그-가능도 최대화(MLE), 사전분포 결합(MAP), 섀넌 엔트로피($H$), 크로스 엔트로피($H(P, Q)$), KL 발산($D_{KL}(P\|Q)$).
- **🔥 3개 분야 대통합**:
  - MSE 최소화 $\iff$ 정규분포 오차 가정의 **MLE**
  - 이진 크로스 엔트로피 최소화 $\iff$ 베르누이 분포 **MLE**
  - Ridge(L2) 정규화 $\iff$ 가우시안 사전분포 **MAP** / Lasso(L1) $\iff$ 라플라스 사전분포 **MAP**
- **실제 숫자 직관**: 동전을 10번 던져 앞면이 7번 나오면 MLE는 $\hat{p} = 0.70$입니다. 하지만 "공정한 동전에 가깝다"는 $\text{Beta}(5, 5)$ 사전분포를 쓰면 MAP는 $\frac{7+4}{10+8} \approx 0.61$로 극단적 과적합을 완화합니다.
- **파이썬 코딩 미션**:
  - [ ] `scipy.optimize.minimize`로 직접 로그-가능도 함수를 작성해 선형회귀·로지스틱·포아송 파라미터 추정 후 `statsmodels` 결과와 일치 확인
  - [ ] KL 발산의 비대칭성($D_{KL}(P\|Q) \ne D_{KL}(Q\|P)$)을 숫자·그래프로 검증

### Step 4-2. 🟢 `📐 고급 통계 › 일반화 선형 모델과 혼합 모델 (GLM, Multivariate Normal, GMM & EM Algorithm)`
- **선수 지식**: Step 1-4, Step 4-1 *(🟡 심화 스킵 가능: 지수족 정준형 유도, EM 알고리즘 ELBO 하한 증명)*
- **핵심 개념**: 일반화 선형 모델(GLM: 연결함수로 로지스틱·포아송·감마 회귀 통합), 다변량 정규분포와 공분산 타원, **마할라노비스 거리**(상관관계를 반영한 이상치 거리), 가우시안 혼합 모델(GMM)과 EM(Expectation-Maximization) 알고리즘.
- **실제 숫자 직관**: 키 185cm와 몸무게 55kg은 각각 단독 분포에선 정상 범위 안이지만, 키-몸무게 양의 상관관계를 반영한 공분산 행렬 기반 **마할라노비스 거리**로 측정하면 명백한 이상치로 잡힙니다.
- **파이썬 코딩 미션**:
  - [ ] 2D GMM + EM 알고리즘을 NumPy로 밑바닥 구현해 가우시안 타원이 수렴하는 과정 시각화
  - [ ] 유클리드 거리 vs 마할라노비스 거리 기반 이상치 탐지 성능 비교
- **실제 데이터 적용**: ① **NYC Taxi** 또는 자전거 대여(**Bike Sharing**) 카운트 데이터에 포아송·음이항 GLM 적용(`statsmodels`) ② 다변량 센서/고객 데이터 세그멘테이션.

### Step 4-3. 🟢 `📐 베이지안 통계 › 베이지안 추론과 MCMC (Bayesian Inference, Conjugate Priors & MCMC)`
- **선수 지식**: Step 3-1, Step 4-1 *(🟡 심화 스킵 가능: HMC/NUTS 해밀토니안 동역학, 변분추론 Variational Inference)*
- **핵심 개념**: 빈도주의 신뢰구간 vs 베이지안 신용구간(Credible Interval: "B가 A보다 좋을 확률이 94%"), Beta-Binomial 켤레 사전분포, 해석적 적분이 불가능한 사후분포를 근사하는 MCMC(Metropolis-Hastings), 계층적 베이지안(Hierarchical Bayes)의 부분 풀링(Partial Pooling).
- **실제 숫자 직관**: 신규 배너 A가 20명 중 3명 클릭(15%)했을 때, 단순 비율은 과대추정 위험이 큽니다. 과거 평균 클릭률 5% 사전분포를 반영한 베이지안 사후분포는 추정치를 ~7~8%로 안정화하며, "이 배너를 채택했을 때의 기대 손실(Expected Loss)"까지 계산해 줍니다.
- **파이썬 코딩 미션**:
  - [ ] 순수 Python 30줄로 **Metropolis-Hastings MCMC 샘플러** 밑바닥 구현 및 트레이스 플롯(수렴 진단) 확인
  - [ ] 베이지안 A/B 테스트(`P(B > A)` 및 Expected Loss) 구현
- **실제 데이터 적용**: **Cookie Cats** 또는 다중 캠페인/지점 전환율 데이터에 `PyMC`로 계층적 베이지안 모델 적용(소표본 지점의 극단값이 전체 평균 쪽으로 수축하는 Shrinkage 확인).

### Step 4-4. 🟢 `📐 인과추론 › 관측 데이터의 인과 효과 추정 (Causal Inference: DAG, PSM, DiD & IV)`
- **선수 지식**: Step 3-4, Step 4-2 *(🟡 심화 스킵 가능: 도구변수 2SLS 정밀 증명, 이중강건추정 DR, Pearl의 Do-Calculus)*
- **핵심 개념**: 상관 $\ne$ 인과, 인과 그래프(DAG: 교란변수·충돌변수·매개변수), 심슨의 역설, 무작위 실험(A/B 테스트)이 불가능할 때의 관측 데이터 인과 추정 3대 기법 — **성향점수 매칭(PSM)**, **이중차분법(DiD)**, **도구변수(IV)**.
- **실제 숫자 직관**: "할인 쿠폰을 쓴 고객의 구매율이 2배 높다"는 집계는 원래 살 의향이 높은 고객이 쿠폰을 챙겨 쓴 **선택편향(Selection Bias)** 때문입니다. 성향점수 매칭으로 동일 구매 성향 유저끼리 짝지어 비교하면 순수 쿠폰 효과가 +100%가 아니라 +8%p로 바로잡힙니다.
- **파이썬 코딩 미션**:
  - [ ] 교란변수·충돌변수가 들어간 합성 데이터 생성 후, 충돌변수를 회귀에 넣었을 때 오히려 가짜 상관이 생기는 **버크슨 역설(Collider Bias)** 직접 재현
- **실제 데이터 적용**: 인과추론의 대표 실제 데이터셋 **LaLonde 직업훈련 데이터셋** (실제 무작위 실험 RCT 정답 + 관측 비교군을 둘 다 제공!)에서 단순 평균 비교가 얼마나 틀리는지 보고, PSM과 회귀보정으로 진짜 인과효과를 복원.

### Step 4-5. 🟡 *(선택 심화 트랙 — 실무 관심사에 따라 택1~2)*
- **트랙 A — `📐 시계열 통계 › 정상성·자기상관과 ARIMA·칼만 필터 (Time Series: Stationarity, ACF/PACF, ARIMA & Kalman Filter)`**
  - 핵심: 정상성(ADF 검정), 차분, 자기상관(ACF/PACF), SARIMAX, 상태공간 모델과 칼만 필터(노이즈 속 진짜 상태 추적).
  - 실제 데이터: 일별/시간별 트래픽·전력 수요·금융 수익률 데이터.
- **트랙 B — `📐 생존 분석 › 중도절단 데이터와 위험모형 (Survival Analysis: Kaplan-Meier & Cox Proportional Hazards)`**
  - 핵심: 우측 중도절단(아직 이탈하지 않은 현 고객을 버리면 편향 발생!), Kaplan-Meier 생존곡선, Cox 비례위험모형.
  - 실제 데이터: 통신/구독 서비스 고객 이탈(Telco Churn) 데이터.

---

## 💡 곁들이면 직관이 2배 빨라지는 무료 보조 자료

| 단계 | 추천 자료 | 활용 시점 |
| :--- | :--- | :--- |
| Phase 1~2 | **3Blue1Brown** — *Essence of Linear Algebra* / *Essence of Calculus* (YouTube) | 각 스텝 시작 전 15분 영상으로 기하학적 그림 먼저 머리에 넣기 |
| Phase 2-2 | **Andrej Karpathy** — *micrograd* | Step 2-2 자동미분 엔진 직접 구현할 때 참고 |
| Phase 3 | **Seeing Theory** (Brown Univ. 인터랙티브 웹) | 분포·CLT·신뢰구간 직관이 헷갈릴 때 브라우저에서 직접 만져보기 |
| Phase 4 | **StatQuest** (YouTube) / **Causal Inference for the Brave and True** (무료 Python 온라인 책) | MLE·GLM·베이지안·인과추론을 파이썬 코드와 함께 깊게 볼 때 |
