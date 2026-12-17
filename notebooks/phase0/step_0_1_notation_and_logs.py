import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium")


@app.cell
def _():
    from pathlib import Path

    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy as np
    import pandas as pd
    from scipy import special as scipy_special
    from scipy import stats as scipy_stats

    # macOS 한글 폰트 및 마이너스·수식 기호 깨짐 방지
    plt.rcParams["font.family"] = "sans-serif"
    plt.rcParams["font.sans-serif"] = ["Apple SD Gothic Neo", "AppleGothic", "DejaVu Sans"]
    plt.rcParams["axes.unicode_minus"] = False
    plt.rcParams["mathtext.fontset"] = "cm"
    return Path, mo, np, pd, plt, scipy_special, scipy_stats


@app.cell
def _(mo):
    mo.md(r"""
    # Phase 0-1. 수식 기호와 함수의 코드화

    **교과서 목차**: 🟢 `📐 기초 대수 › 수식 기호와 함수의 코드화 (Mathematical Notation & Functions)` *(선수: 없음)*

    ### 오늘의 학습 목표 (끝나고 말로 설명할 수 있어야 할 3가지)
    1. $\sum$, $\prod$, $\arg\max$, $\mathbb{I}[\cdot]$ 같은 수학 기호를 즉시 파이썬/NumPy 코드로 번역할 수 있다.
    2. 확률 모델에서 왜 확률을 그대로 곱하지 않고 **로그($\ln$)**를 씌워 더하는지(`float64` 언더플로) 숫자로 설명할 수 있다.
    3. 지수함수($e^x$) 오버플로를 막는 **Log-Sum-Exp 트릭**과 **수치적으로 안정적인 Softmax**를 밑바닥부터 구현할 수 있다.

    > 💡 **진행 방법 (하이브리드 모드)**
    > 1~3절은 슬라이더와 드롭다운을 조작하며 직관을 먼저 잡으세요.
    > 4절의 `# TODO` 함수 2개를 직접 채우고 셀을 실행(`Cmd + Enter`)하면 바로 아래 자동 채점기가 `scipy` 정답과 비교해 줍니다.
    """)


@app.cell
def _(mo):
    mo.md(r"""
    ---
    ## 1. 수식 ↔ 파이썬 1:1 번역 치트시트

    수학 기호는 사실 **타입이 있는 함수·반복문의 압축 표기**일 뿐입니다.

    | 수학 기호 | 의미 | 파이썬 / NumPy 번역 | 개발자 주의 포인트 |
    | :--- | :--- | :--- | :--- |
    | $f: \mathbb{R}^n \to \mathbb{R}$ | $n$차원 실수 벡터를 받아 스칼라 반환 | `def f(x: np.ndarray) -> float:` | 수학의 함수 정의 = 타입 시그니처 |
    | $\sum_{i=1}^{n} x_i$ | 원소들의 합 | `np.sum(x)` | `for` 루프 누적합의 축약 |
    | $\prod_{i=1}^{n} x_i$ | 원소들의 곱 | `np.prod(x)` | 확률이 많아지면 `0.0` 언더플로 위험! |
    | $\bar{x} = \frac{1}{n}\sum_{i=1}^{n} x_i$ | 산술평균 | `np.mean(x)` | 이상치(극단값)에 민감 |
    | $\arg\max_i s_i$ | 최댓값을 만드는 **인덱스** | `np.argmax(s)` | 최댓값(`np.max`)이 아니라 **위치**! |
    | $\exp(x) = e^x$ | 자연지수함수 ($e \approx 2.71828$) | `np.exp(x)` | `x > 709.78`이면 `float64` 오버플로(`inf`) |
    | $\ln(x) = \log_e(x)$ | 자연로그 (밑이 $e$) | `np.log(x)` | `np.log`는 상용로그($\log_{10}$)가 아님! |
    | $\ln(a \cdot b) = \ln a + \ln b$ | **곱셈 → 덧셈 변환** | `np.log(a) + np.log(b)` | 통계·ML에서 로그를 쓰는 핵심 이유 |
    | $\mathbb{I}[x > 0]$ | 지시함수 (참=1, 거짓=0) | `(x > 0).astype(float)` | 조건부 합·정확도 계산에 자주 등장 |
    """)


@app.cell
def _(mo, np):
    _scores = np.array([1.2, 4.7, 2.3, 4.1])
    _labels = ["고양이", "강아지", "토끼", "여우"]

    _max_val = float(np.max(_scores))
    _argmax_idx = int(np.argmax(_scores))
    _ln_100 = float(np.log(100.0))
    _log10_100 = float(np.log10(100.0))
    _indicator = (_scores > 3.0).astype(int)

    mo.md(
        f"""
        **빠른 동작 확인 (`scores = {_scores.tolist()}`)**
        - {np.exp(-10)} {2.71828 ** 4.6052}
        - `np.max(scores)` = `{_max_val}` vs `np.argmax(scores)` = `{_argmax_idx}` (`{_labels[_argmax_idx]}`)
        - `np.log(100)` (자연로그 $\\ln 100$) = `{_ln_100:.4f}` vs `np.log10(100)` = `{_log10_100:.1f}`
        - 지시함수 $\\mathbb{{I}}[s_i > 3.0]$ = `{_indicator.tolist()}` → 합계 `{int(_indicator.sum())}개`
        """
    )


@app.cell
def _(mo):
    p_slider = mo.ui.slider(
        start=0.01,
        stop=0.90,
        step=0.01,
        value=0.10,
        label="단일 사건 확률 p",
        show_value=True,
    )
    n_slider = mo.ui.slider(
        start=10,
        stop=600,
        step=10,
        value=350,
        label="독립 사건 반복 횟수 N",
        show_value=True,
    )

    mo.vstack(
        [
            mo.md(
                r"""
                ---
                ## 2. 인터랙티브 실험 ① — `float64` 언더플로와 로그의 마법

                데이터가 $N$개 있을 때 동시 확률(가능도, Likelihood)은 각 확률을 모두 곱해 구합니다: $\prod_{i=1}^{N} p_i$.
                슬라이더를 움직여 **`p = 0.10`, `N = 350` 근처에서 `float64`가 어떻게 무너지는지** 확인해 보세요.
                """
            ),
            mo.hstack([p_slider, n_slider], justify="start", gap=2),
        ]
    )
    return n_slider, p_slider


@app.cell
def _(mo, n_slider, np, p_slider, plt):
    _p = float(p_slider.value)
    _n = int(n_slider.value)
    _ks = np.arange(1, _n + 1, dtype=np.float64)

    _naive_probs = _p**_ks
    _log_probs = _ks * np.log(_p)

    _final_naive = float(_naive_probs[-1])
    _final_log = float(_log_probs[-1])
    _underflow_indices = np.where(_naive_probs == 0.0)[0]
    _first_zero = int(_ks[_underflow_indices[0]]) if len(_underflow_indices) > 0 else None

    _fig, (_ax1, _ax2) = plt.subplots(1, 2, figsize=(11, 4))

    _ax1.plot(_ks, _naive_probs, color="#e11d48", linewidth=2)
    _ax1.set_yscale("log")
    _ax1.set_title(f"나이브 곱셈: p^k (p={_p:.2f})")
    _ax1.set_xlabel("반복 횟수 k")
    _ax1.set_ylabel("확률 p^k (로그 축)")
    _ax1.grid(True, alpha=0.3)
    if _first_zero is not None:
        _ax1.axvline(_first_zero, color="#111827", linestyle="--", alpha=0.8)
        _ax1.text(
            _first_zero,
            1e-100,
            f" k={_first_zero}부터 0.0 소실!",
            fontsize=9,
            color="#111827",
        )

    _ax2.plot(_ks, _log_probs, color="#2563eb", linewidth=2)
    _ax2.set_title(f"로그 합: k · ln(p) (p={_p:.2f})")
    _ax2.set_xlabel("반복 횟수 k")
    _ax2.set_ylabel("로그 확률 ln(p^k)")
    _ax2.grid(True, alpha=0.3)

    plt.tight_layout()

    if _final_naive == 0.0:
        _status = mo.callout(
            mo.md(
                f"**언더플로 발생!** `p={_p:.2f}`를 `N={_n}`번 곱하면 `float64` 최소 양수($\\approx 5 \\times 10^{{-324}}$) 아래로 떨어져 "
                f"`{_p:.2f}^{_n} == 0.0`이 됩니다 (`k={_first_zero}`부터 정보 완전 소실). "
                f"반면 로그 합은 **`{_final_log:.2f}`**로 안전하게 크기를 보존합니다."
            ),
            kind="danger",
        )
    else:
        _status = mo.callout(
            mo.md(
                f"현재 `p={_p:.2f}`, `N={_n}` → 나이브 곱셈 = **`{_final_naive:.3e}`**, 로그 합 = **`{_final_log:.2f}`**. "
                f"`p`를 줄이거나 `N`을 늘려 언더플로 경계를 넘겨 보세요!"
            ),
            kind="info",
        )

    mo.vstack([_status, _fig])


@app.cell
def _(Path, pd):
    _data_path = Path(__file__).resolve().parents[2] / "data" / "california_housing.csv"
    if _data_path.exists():
        housing_df = pd.read_csv(_data_path)
    else:
        from sklearn.datasets import fetch_california_housing

        _bunch = fetch_california_housing(
            data_home=str(_data_path.parent / ".sklearn_cache"),
            as_frame=True,
        )
        housing_df = _bunch.frame.copy()
        _data_path.parent.mkdir(parents=True, exist_ok=True)
        housing_df.to_csv(_data_path, index=False)
    return (housing_df,)


@app.cell
def _(mo):
    col_dropdown = mo.ui.dropdown(
        options={
            "Population (구역 인구수 — 극심한 우편향)": "Population",
            "AveOccup (가구당 평균 인원 — 극단치 존재)": "AveOccup",
            "MedInc (구역 중위소득, 만 달러)": "MedInc",
            "MedHouseVal (주택 중위가격, 10만 달러)": "MedHouseVal",
        },
        value="Population (구역 인구수 — 극심한 우편향)",
        label="실제 데이터 컬럼 선택 (California Housing, 20,640행)",
    )

    mo.vstack(
        [
            mo.md(
                r"""
                ---
                ## 3. 인터랙티브 실험 ② — 실제 데이터에 $\ln(1 + x)$를 씌우는 이유

                현실의 돈·인구·트래픽 데이터는 대부분 **오른쪽 꼬리가 긴 분포(Right-Skewed)**입니다.
                아래 실제 캘리포니아 센서스 데이터(20,640개 구역)에서 원본 분포와 `np.log1p(x)` $= \ln(1 + x)$ 변환 후 분포를 비교해 보세요.

                > **왜 `log(x)`가 아니라 `log1p(x)`인가요?**
                > 1. 데이터에 `0`이 섞여 있으면 $\ln(0) = -\infty$로 폭발하지만, $\ln(1 + 0) = 0$으로 안전합니다.
                > 2. $x$가 아주 작을 때(`1e-12`) `np.log(1 + x)`는 부동소수점 반올림으로 `0`이 되지만, `np.log1p(x)`는 정밀도를 유지합니다.
                """
            ),
            col_dropdown,
        ]
    )
    return (col_dropdown,)


@app.cell
def _(col_dropdown, housing_df, mo, np, pd, plt, scipy_stats):
    _col = col_dropdown.value
    _raw = housing_df[_col].to_numpy(dtype=np.float64)
    _logged = np.log1p(_raw)

    _fig, (_ax1, _ax2) = plt.subplots(1, 2, figsize=(11, 4))

    _ax1.hist(_raw, bins=60, color="#f97316", alpha=0.8, edgecolor="white", linewidth=0.3)
    _ax1.axvline(np.mean(_raw), color="#111827", linestyle="--", linewidth=1.8, label=f"평균 {np.mean(_raw):.2f}")
    _ax1.axvline(np.median(_raw), color="#2563eb", linestyle="-", linewidth=1.8, label=f"중앙값 {np.median(_raw):.2f}")
    _ax1.set_title(f"원본: {_col} (왜도 {scipy_stats.skew(_raw):.2f})")
    _ax1.set_xlabel(_col)
    _ax1.set_ylabel("구역 수")
    _ax1.legend()
    _ax1.grid(True, alpha=0.25)

    _ax2.hist(_logged, bins=60, color="#10b981", alpha=0.85, edgecolor="white", linewidth=0.3)
    _ax2.axvline(np.mean(_logged), color="#111827", linestyle="--", linewidth=1.8, label=f"평균 {np.mean(_logged):.2f}")
    _ax2.axvline(np.median(_logged), color="#2563eb", linestyle="-", linewidth=1.8, label=f"중앙값 {np.median(_logged):.2f}")
    _ax2.set_title(f"log1p 변환: ln(1 + {_col}) (왜도 {scipy_stats.skew(_logged):.2f})")
    _ax2.set_xlabel(f"ln(1 + {_col})")
    _ax2.set_ylabel("구역 수")
    _ax2.legend()
    _ax2.grid(True, alpha=0.25)

    plt.tight_layout()

    _summary_df = pd.DataFrame(
        [
            {
                "구분": f"원본 ({_col})",
                "평균 (Mean)": round(float(np.mean(_raw)), 3),
                "중앙값 (Median)": round(float(np.median(_raw)), 3),
                "최댓값 (Max)": round(float(np.max(_raw)), 3),
                "왜도 (Skewness, 0에 가까울수록 대칭)": round(float(scipy_stats.skew(_raw)), 3),
            },
            {
                "구분": f"log1p({_col})",
                "평균 (Mean)": round(float(np.mean(_logged)), 3),
                "중앙값 (Median)": round(float(np.median(_logged)), 3),
                "최댓값 (Max)": round(float(np.max(_logged)), 3),
                "왜도 (Skewness, 0에 가까울수록 대칭)": round(float(scipy_stats.skew(_logged)), 3),
            },
        ]
    )

    mo.vstack([_fig, mo.ui.table(_summary_df, selection=None)])


@app.cell
def _(mo):
    mo.md(r"""
    ---
    ## 4. 🛠️ 하이브리드 코딩 미션 (직접 구현 2개)

    ### 미션 1: 오버플로를 막는 `my_logsumexp(x)` 구현

    통계·딥러닝에서는 로그 값들 $x_1, \dots, x_n$을 다시 확률 공간에서 더한 뒤 로그를 취하는 **Log-Sum-Exp** 연산이 매우 자주 나옵니다:

    $$\text{LSE}(x) = \ln\left(\sum_{i=1}^{n} e^{x_i}\right)$$

    하지만 `x = np.array([1000.0, 1001.0, 1002.0])`에 그대로 `np.log(np.sum(np.exp(x)))`를 실행하면 $e^{1000} = \infty$ (**Overflow!**)가 터져 결과도 `inf`가 됩니다.

    **해결 트릭**: 최댓값 $m = \max_i x_i$를 밖으로 빼내세요!

    $$\ln\left(\sum_{i=1}^{n} e^{x_i}\right) = \ln\left(e^m \sum_{i=1}^{n} e^{x_i - m}\right) = m + \ln\left(\sum_{i=1}^{n} e^{x_i - m}\right)$$

    이제 모든 항에서 $x_i - m \le 0$이므로 $e^{x_i - m} \in (0, 1]$ — **절대 오버플로가 나지 않습니다!**

    아래 셀의 `# TODO`를 채우고 실행(`Cmd + Enter`)해 보세요. (`scipy.special.logsumexp` 사용 금지, NumPy 기본 연산만 사용)
    """)


@app.cell
def _(np):
    def my_logsumexp(x: np.ndarray) -> float:
        """수치적으로 안정적인 Log-Sum-Exp를 계산합니다.

        Args:
            x: 1차원 실수 NumPy 배열 (예: np.array([1000.0, 1001.0, 1002.0]))

        Returns:
            ln(sum(exp(x)))에 해당하는 float 스칼라 값
        """
        x = np.asarray(x, dtype=np.float64)
        # TODO: 최댓값 m을 빼는 트릭으로 오버플로/언더플로 없는 Log-Sum-Exp를 구현하세요. (3~4줄)
        m = np.max(x)
        shifted = x - m
        exp_sum = np.sum(np.exp(shifted))
        return m + np.log(exp_sum)

    return (my_logsumexp,)


@app.cell
def _(mo, my_logsumexp, np, scipy_special):
    _test_cases = [
        ("일반 양수", np.array([1.0, 2.0, 3.0])),
        ("오버플로 유발 (큰 양수)", np.array([1000.0, 1001.0, 1002.0])),
        ("언더플로 유발 (큰 음수)", np.array([-1000.0, -1001.0, -1002.0])),
        ("음수·양수 혼합", np.array([-50.0, 0.0, 50.0, 50.5])),
    ]

    try:
        _rows = []
        _all_passed = True
        for _name, _arr in _test_cases:
            _got = float(my_logsumexp(_arr))
            _expected = float(scipy_special.logsumexp(_arr))
            _ok = bool(np.isfinite(_got) and np.allclose(_got, _expected, atol=1e-10))
            _all_passed = _all_passed and _ok
            _rows.append(
                f"| {_name} | `{_got:.6f}` | `{_expected:.6f}` | {'✅ 통과' if _ok else '❌ 불일치'} |"
            )

        _table = (
            "| 테스트 케이스 | 내 구현 (`my_logsumexp`) | 정답 (`scipy`) | 결과 |\n"
            "| :--- | :---: | :---: | :---: |\n"
            + "\n".join(_rows)
        )
        _result_1 = mo.callout(
            mo.md(
                ("**🎉 미션 1 통과!** 모든 극단값 테스트에서 `scipy.special.logsumexp`와 일치합니다.\n\n"
                 if _all_passed
                 else "**⚠️ 일부 테스트 실패** — 아래 표를 보고 수식을 다시 점검해 보세요.\n\n")
                + _table
            ),
            kind="success" if _all_passed else "danger",
        )
    except NotImplementedError:
        _result_1 = mo.callout(
            mo.md("⏳ **미션 1 대기 중** — 바로 위 셀의 `my_logsumexp` `# TODO`를 채우고 실행해 주세요."),
            kind="warn",
        )
    except Exception as _e:
        _result_1 = mo.callout(
            mo.md(f"❌ **실행 오류**: `{type(_e).__name__}: {_e}`"),
            kind="danger",
        )

    _result_1


@app.cell
def _(mo):
    mo.md(r"""
    ---
    ### 미션 2: 수치적으로 안정적인 `my_softmax(logits)` 구현

    분류 모델(로지스틱 회귀, 신경망 출력층)은 임의의 실수 점수 벡터 `logits` ($z$)를 **합이 1인 확률분포**로 바꿉니다:

    $$\text{softmax}(z)_i = \frac{e^{z_i}}{\sum_{j=1}^{n} e^{z_j}}$$

    나이브하게 `np.exp(z) / np.sum(np.exp(z))`를 쓰면 `z = [1000, 1001, 999]`에서 `inf / inf = nan`이 터집니다.

    **힌트 (두 가지 방법 중 편한 쪽 선택)**:
    - **방법 A**: 분자·분모에 똑같이 $e^{-m}$을 곱해 `shifted = z - np.max(z)`로 먼저 이동한 뒤 `exp` 비율 계산
    - **방법 B**: 미션 1의 `my_logsumexp`를 재사용해 $\exp(z - \text{LSE}(z))$ 한 줄로 계산!

    아래 셀의 `# TODO`를 채우고 실행해 보세요.
    """)


@app.cell
def _(np):
    def my_softmax(logits: np.ndarray) -> np.ndarray:
        """수치적으로 안정적인 Softmax 확률분포를 계산합니다.

        Args:
            logits: 1차원 실수 점수 배열

        Returns:
            모든 원소가 0 이상이고 합이 1인 1차원 NumPy 배열
        """
        z = np.asarray(logits, dtype=np.float64)
        # TODO: 오버플로/언더플로 없는 Softmax를 구현하세요. (방법 A 또는 my_logsumexp 활용)
        # _ = my_logsumexp  # 방법 B를 쓰지 않을 경우 지워도 됩니다.
        m = np.max(z)
        shifted = z - m
        exp_z = np.exp(shifted)
        exp_sum = np.sum(exp_z)
        return exp_z / exp_sum

    return (my_softmax,)


@app.cell
def _(mo, my_softmax, np, scipy_special):
    _test_cases = [
        ("일반 점수", np.array([2.0, 1.0, 0.1])),
        ("오버플로 유발 (+1000 이동)", np.array([1002.0, 1001.0, 1000.1])),
        ("언더플로 유발 (-1000 이동)", np.array([-998.0, -999.0, -999.9])),
        ("동일 점수 (균등분포)", np.array([5.0, 5.0, 5.0, 5.0])),
    ]

    try:
        _rows = []
        _all_passed = True
        for _name, _arr in _test_cases:
            _got = np.asarray(my_softmax(_arr), dtype=np.float64)
            _expected = scipy_special.softmax(_arr)
            _sum_ok = bool(np.isclose(np.sum(_got), 1.0, atol=1e-10))
            _nonneg_ok = bool(np.all(_got >= 0.0))
            _val_ok = bool(np.all(np.isfinite(_got)) and np.allclose(_got, _expected, atol=1e-10))
            _ok = _sum_ok and _nonneg_ok and _val_ok
            _all_passed = _all_passed and _ok
            _rows.append(
                f"| {_name} | `{np.round(_got, 4).tolist()}` | `{np.round(_expected, 4).tolist()}` | "
                f"`{float(np.sum(_got)):.4f}` | {'✅ 통과' if _ok else '❌ 불일치'} |"
            )

        _table = (
            "| 테스트 케이스 | 내 구현 (`my_softmax`) | 정답 (`scipy`) | 합계 | 결과 |\n"
            "| :--- | :--- | :--- | :---: | :---: |\n"
            + "\n".join(_rows)
        )
        _result_2 = mo.callout(
            mo.md(
                ("**🎉 미션 2 통과!** `+1000`을 더해도 `-1000`을 빼도 확률분포가 정확히 일치합니다.\n\n"
                 if _all_passed
                 else "**⚠️ 일부 테스트 실패** — 아래 표를 확인해 보세요.\n\n")
                + _table
            ),
            kind="success" if _all_passed else "danger",
        )
    except NotImplementedError:
        _result_2 = mo.callout(
            mo.md("⏳ **미션 2 대기 중** — 바로 위 셀의 `my_softmax` `# TODO`를 채우고 실행해 주세요."),
            kind="warn",
        )
    except Exception as _e:
        _result_2 = mo.callout(
            mo.md(f"❌ **실행 오류**: `{type(_e).__name__}: {_e}`"),
            kind="danger",
        )

    _result_2


@app.cell
def _(mo):
    mo.md(r"""
    ---
    ## 5. 🎓 마무리 이해 체크 (면접 구두 설명 수준)

    미션 1·2를 모두 통과하셨다면, 아래 3가지 질문에 머릿속(또는 채팅)으로 1~2문장씩 답해 보세요!

    - **🟢 Q1.** `📐 기초 대수 › 로그 함수의 수치 안정성 (Logarithms & Numerical Stability)`
      확률 모델에서 여러 사건의 동시 확률 $\prod p_i$ 대신 로그 합 $\sum \ln p_i$을 계산하는 이유 두 가지는 무엇인가요? *(힌트: 컴퓨터 부동소수점 + 미분 편의성)*
    - **🟢 Q2.** `📐 기초 대수 › 지수·로그 스케일 변환 (Log-Sum-Exp & Softmax)`
      Softmax의 입력 벡터 `logits`의 모든 원소에 똑같이 `+1000`을 더해도 출력 확률분포가 완전히 동일한 수학적 이유는 무엇인가요?
    - **🟢 Q3.** `📐 기초 대수 › 데이터 로그 변환 (Log Transformation)`
      인구수·매출처럼 오른쪽 꼬리가 긴 실제 데이터에 `log(x)` 대신 `log1p(x)`를 쓰는 이유와, 변환 후 평균·중앙값·왜도가 어떻게 변했는지 설명해 보세요.

    👉 **다 끝나시면 채팅으로 "Phase 0-1 완료!"라고 알려주세요.** 구현하신 코드를 리뷰하고 바로 **Step 0-2 (좌표계·거리·삼각함수 + k-NN)**로 넘어갑니다!
    """)


if __name__ == "__main__":
    app.run()
