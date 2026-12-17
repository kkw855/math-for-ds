import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium")


@app.cell
def _():
    from pathlib import Path
    import time

    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy as np
    import pandas as pd
    from scipy.spatial import distance as scipy_dist

    # macOS 한글 폰트 및 마이너스·수식 기호 깨짐 방지
    plt.rcParams["font.family"] = "sans-serif"
    plt.rcParams["font.sans-serif"] = ["Apple SD Gothic Neo", "AppleGothic", "DejaVu Sans"]
    plt.rcParams["axes.unicode_minus"] = False
    plt.rcParams["mathtext.fontset"] = "cm"
    return Path, mo, np, pd, plt, scipy_dist, time


@app.cell
def _(mo):
    mo.md(r"""
    # Phase 0-2. 좌표계 · 거리 · 삼각함수와 k-NN

    **교과서 목차**: 🟢 `📐 기초 기하 › 좌표계·거리·삼각함수 (Coordinate Geometry, Distance & Trigonometry)` *(선수: Step 0-1)*

    ### 오늘의 학습 목표 (끝나고 말로 설명할 수 있어야 할 3가지)
    1. 피타고라스 정리를 $n$차원으로 확장한 **L2(유클리드) 거리**와 격자 이동 **L1(맨해튼) 거리**의 차이를 설명할 수 있다.
    2. $\cos\theta$가 왜 벡터의 **크기(Scale)를 무시하고 방향(취향 비중)만 비교**하는지 숫자로 설명할 수 있다.
    3. 실제 데이터에서 **피처 스케일링(표준화)** 없이 거리를 재면 왜 최근접 이웃(k-NN)이 망가지는지 체험하고, 직접 k-NN 검색기를 구현할 수 있다.

    > 💡 **진행 방법 (하이브리드 모드)**
    > 1~3절은 슬라이더와 토글을 움직이며 기하학적 직관을 잡으세요.
    > 4절의 `# TODO` 함수 2개(`my_distances`, `find_knn`)를 채우고 실행하면 `scipy`·`scikit-learn` 정답과 자동 비교되며, 맨 아래 실제 캘리포니아 지도에 내가 만든 k-NN 결과가 표시됩니다.
    """)


@app.cell
def _(mo):
    mo.md(r"""
    ---
    ## 1. 거리 · 각도 핵심 공식 치트시트

    데이터 행 하나($d$개 피처)는 $d$차원 공간 위의 **점(또는 원점에서 뻗은 화살표)**입니다. "두 데이터가 얼마나 비슷한가?"는 결국 **두 점 사이의 거리 또는 각도** 문제입니다.

    | 개념 | 수식 | 파이썬 / NumPy 번역 | 핵심 직관 |
    | :--- | :--- | :--- | :--- |
    | **L1 (맨해튼) 거리** | $d_1(a, b) = \sum_{i=1}^{n} \lvert a_i - b_i \rvert$ | `np.sum(np.abs(a - b))` | 격자 도로 이동 거리, 이상치에 덜 민감 |
    | **L2 (유클리드) 거리** | $d_2(a, b) = \sqrt{\sum_{i=1}^{n} (a_i - b_i)^2}$ | `np.sqrt(np.sum((a - b) ** 2))` | 피타고라스 직선 최단 거리 (큰 오차에 제곱 페널티) |
    | **라디안 (Radian)** | $\text{rad} = \text{deg} \times \frac{\pi}{180}$ | `np.deg2rad(deg)` | $90^\circ = \frac{\pi}{2}$, $180^\circ = \pi$ (`np.sin`/`np.cos` 입력 단위) |
    | **코사인 유사도** | $\cos\theta = \frac{\sum_{i=1}^{n} a_i b_i}{\|a\|_2 \|b\|_2}$ | `np.sum(a * b) / (norm_a * norm_b)` | `-1`(정반대) ~ `0`(직교) ~ `+1`(같은 방향) |
    | **코사인 거리** | $d_{\cos}(a, b) = 1 - \cos\theta$ | `1.0 - cos_sim` | `0`(완전 같은 방향) ~ `2`(정반대 방향) |

    > **실제 숫자 직관**: 유저 A = `(10, 20)`, 유저 B = `(100, 200)`
    > - L2 거리 = $\sqrt{90^2 + 180^2} \approx 201.25$ (아주 멀다!)
    > - 코사인 유사도 = $\frac{10\cdot 100 + 20\cdot 200}{\sqrt{500}\cdot\sqrt{50000}} = \frac{5000}{5000} = 1.0$, 코사인 거리 = **`0.0`** (소비 비중 1:2로 취향 방향 100% 일치!)
    """)


@app.cell
def _(mo):
    angle_slider = mo.ui.slider(
        start=0,
        stop=360,
        step=5,
        value=45,
        label="벡터 B의 각도 θ (도, °)",
        show_value=True,
    )
    scale_slider = mo.ui.slider(
        start=0.5,
        stop=5.0,
        step=0.5,
        value=3.0,
        label="벡터 B의 길이 배율 r",
        show_value=True,
    )

    mo.vstack(
        [
            mo.md(r"""
            ---
            ## 2. 인터랙티브 실험 ① — 각도 · 길이 변화와 L1/L2 단위원

            기준 벡터 $A = (1, 0)$에 대해, 벡터 $B = r(\cos\theta, \sin\theta)$의 **각도 $\theta$**와 **길이 $r$**을 따로 움직여 보세요.
            - **실험 포인트**: `θ = 0°` 또는 `45°`에 고정하고 **길이 배율 `r`만 0.5 → 5.0으로 바꿔 보세요.** L1·L2 거리는 크게 변하지만 코사인 거리는 어떻게 되나요?
            - **오른쪽 그래프**: 원점에서 거리가 `1`인 점들의 등고선입니다. *(L1=마름모, L2=원 — 이 그림이 Phase 2-4 Lasso vs Ridge 정규화에서 그대로 재등장합니다!)*
            """),
            mo.hstack([angle_slider, scale_slider], justify="start", gap=2),
        ]
    )
    return angle_slider, scale_slider


@app.cell
def _(angle_slider, mo, np, plt, scale_slider):
    _deg = float(angle_slider.value)
    _rad = np.deg2rad(_deg)
    _r = float(scale_slider.value)

    _a = np.array([1.0, 0.0])
    _b = np.array([_r * np.cos(_rad), _r * np.sin(_rad)])

    _l1 = float(np.sum(np.abs(_a - _b)))
    _l2 = float(np.sqrt(np.sum((_a - _b) ** 2)))
    _cos_sim = float(np.sum(_a * _b) / (np.linalg.norm(_a) * np.linalg.norm(_b)))
    _cos_dist = 1.0 - _cos_sim

    _fig, (_ax1, _ax2) = plt.subplots(1, 2, figsize=(11, 4.6))

    # 왼쪽: 두 벡터와 L1/L2 경로 시각화
    _ax1.axhline(0, color="#9ca3af", linewidth=0.8)
    _ax1.axvline(0, color="#9ca3af", linewidth=0.8)
    _ax1.quiver(0, 0, _a[0], _a[1], angles="xy", scale_units="xy", scale=1, color="#2563eb", width=0.012, label="A = (1, 0)")
    _ax1.quiver(0, 0, _b[0], _b[1], angles="xy", scale_units="xy", scale=1, color="#e11d48", width=0.012, label=f"B = ({_b[0]:.2f}, {_b[1]:.2f})")

    # L2 직선(초록 점선) & L1 격자 경로(주황 점선)
    _ax1.plot([_a[0], _b[0]], [_a[1], _b[1]], linestyle="--", color="#10b981", linewidth=1.6, label=f"L2 직선 ({_l2:.2f})")
    _ax1.plot([_a[0], _b[0], _b[0]], [_a[1], _a[1], _b[1]], linestyle=":", color="#f97316", linewidth=2.0, label=f"L1 격자 ({_l1:.2f})")

    # 각도 호(arc)
    _arc_t = np.linspace(0, _rad, 60)
    _ax1.plot(0.65 * np.cos(_arc_t), 0.65 * np.sin(_arc_t), color="#6b7280", linewidth=1.3)

    _lim = 5.5
    _ax1.set_xlim(-_lim, _lim)
    _ax1.set_ylim(-_lim, _lim)
    _ax1.set_aspect("equal")
    _ax1.set_title(f"θ = {_deg:.0f}° ({_rad:.2f} rad), 길이 r = {_r:.1f}")
    _ax1.legend(loc="upper left", fontsize=8.5)
    _ax1.grid(True, alpha=0.25)

    # 오른쪽: L1 vs L2 단위원 (거리 = 1 등고선)
    _t = np.linspace(0, 2 * np.pi, 300)
    _ax2.plot(np.cos(_t), np.sin(_t), color="#10b981", linewidth=2.3, label="L2 거리 = 1 (원: x² + y² = 1)")
    _ax2.plot([1, 0, -1, 0, 1], [0, 1, 0, -1, 0], color="#f97316", linewidth=2.3, label="L1 거리 = 1 (마름모: |x| + |y| = 1)")
    _ax2.scatter([np.cos(_rad)], [np.sin(_rad)], color="#e11d48", s=60, zorder=5, label=f"(cos θ, sin θ) = ({np.cos(_rad):.2f}, {np.sin(_rad):.2f})")
    _ax2.axhline(0, color="#9ca3af", linewidth=0.8)
    _ax2.axvline(0, color="#9ca3af", linewidth=0.8)
    _ax2.set_xlim(-1.45, 1.45)
    _ax2.set_ylim(-1.45, 1.45)
    _ax2.set_aspect("equal")
    _ax2.set_title("원점으로부터 거리 = 1인 등고선 (Unit Ball)")
    _ax2.legend(loc="upper right", fontsize=8.5)
    _ax2.grid(True, alpha=0.25)

    plt.tight_layout()

    _card = mo.callout(
        mo.md(
            f"**실시간 거리 비교 (`A=(1, 0)` vs `B=({_b[0]:.2f}, {_b[1]:.2f})`)**\n\n"
            f"- **L1 (맨해튼) 거리**: `{_l1:.3f}`\n"
            f"- **L2 (유클리드) 거리**: `{_l2:.3f}`\n"
            f"- **코사인 유사도 ($\\cos\\theta$)**: `{_cos_sim:.4f}` → **코사인 거리 ($1 - \\cos\\theta$)**: `{_cos_dist:.4f}`"
        ),
        kind="info",
    )
    mo.vstack([_card, _fig])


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
    preset_dropdown = mo.ui.dropdown(
        options={
            "샌프란시스코 베이 인근 부촌 (행 #0: 소득 8.3만$, 인구 322명)": 0,
            "LA 도심 밀집 구역 (행 #4167: 소득 2.1만$, 인구 4,336명)": 4167,
            "내륙 중소 구역 (행 #1025: 소득 3.5만$, 인구 946명)": 1025,
        },
        value="샌프란시스코 베이 인근 부촌 (행 #0: 소득 8.3만$, 인구 322명)",
        label="기준 동네 선택",
    )
    scale_toggle = mo.ui.radio(
        options={
            "원본 스케일 (Raw — 스케일링 안 함)": "raw",
            "표준화 스케일 (Z-score: 평균 0, 표준편차 1)": "scaled",
        },
        value="원본 스케일 (Raw — 스케일링 안 함)",
        label="피처 스케일링 방식",
    )

    mo.vstack(
        [
            mo.md(r"""
            ---
            ## 3. 인터랙티브 실험 ② — 실제 데이터에서 피처 스케일링이 거리를 좌우하는 이유

            California Housing(20,640개 구역)의 4개 피처(`MedInc`, `HouseAge`, `Population`, `MedHouseVal`)로 **기준 동네와 L2 거리가 가장 가까운 Top-8 동네**를 찾아봅니다.

            - **`Population` 범위**: `3 ~ 35,682` (단위: 명)
            - **`MedInc` 범위**: `0.5 ~ 15.0` (단위: 만 달러)

            아래 토글을 **`원본 스케일` ↔ `표준화 스케일`**로 바꿔 보며, 뽑힌 이웃들의 **소득(`MedInc`)과 집값(`MedHouseVal`)**이 기준 동네와 얼마나 비슷해지는지 확인하세요!
            """),
            mo.hstack([preset_dropdown, scale_toggle], justify="start", gap=3),
        ]
    )
    return preset_dropdown, scale_toggle


@app.cell
def _(housing_df, mo, np, pd, plt, preset_dropdown, scale_toggle):
    _features = ["MedInc", "HouseAge", "Population", "MedHouseVal"]
    _q_idx = int(preset_dropdown.value)
    _mode = scale_toggle.value

    _X_raw = housing_df[_features].to_numpy(dtype=np.float64)
    if _mode == "scaled":
        _X = (_X_raw - _X_raw.mean(axis=0)) / _X_raw.std(axis=0)
    else:
        _X = _X_raw

    _q_vec = _X[_q_idx]
    _dists = np.sqrt(np.sum((_X - _q_vec) ** 2, axis=1))
    _dists[_q_idx] = np.inf  # 자기 자신 제외
    _top_k = np.argsort(_dists)[:8]

    _fig, _ax = plt.subplots(figsize=(8.5, 4.8))
    _ax.scatter(
        housing_df["Longitude"],
        housing_df["Latitude"],
        s=3,
        alpha=0.18,
        color="#94a3b8",
        label="전체 캘리포니아 구역 (20,640)",
    )
    _ax.scatter(
        housing_df.loc[_top_k, "Longitude"],
        housing_df.loc[_top_k, "Latitude"],
        s=75,
        color="#10b981" if _mode == "scaled" else "#f97316",
        edgecolor="#111827",
        linewidth=0.8,
        zorder=4,
        label=f"L2 최근접 이웃 Top-8 ({'표준화' if _mode == 'scaled' else '원본 스케일'})",
    )
    _ax.scatter(
        [housing_df.loc[_q_idx, "Longitude"]],
        [housing_df.loc[_q_idx, "Latitude"]],
        s=160,
        marker="*",
        color="#e11d48",
        edgecolor="#111827",
        linewidth=0.8,
        zorder=5,
        label=f"기준 동네 (#{_q_idx})",
    )
    _ax.set_xlabel("경도 (Longitude)")
    _ax.set_ylabel("위도 (Latitude)")
    _ax.set_title(f"피처 L2 거리 기준 유사 동네 Top-8 — {'표준화 적용' if _mode == 'scaled' else '원본 스케일 (Population 지배)'}")
    _ax.legend(loc="upper right", fontsize=8.5)
    _ax.grid(True, alpha=0.25)
    plt.tight_layout()

    _rows = []
    _q_row = housing_df.loc[_q_idx]
    _rows.append(
        {
            "구분": f"★ 기준 동네 (#{_q_idx})",
            "소득 (MedInc)": round(float(_q_row["MedInc"]), 2),
            "연식 (HouseAge)": int(_q_row["HouseAge"]),
            "인구수 (Population)": int(_q_row["Population"]),
            "집값 (MedHouseVal)": round(float(_q_row["MedHouseVal"]), 2),
        }
    )
    for _rank, _idx in enumerate(_top_k, start=1):
        _r = housing_df.loc[_idx]
        _rows.append(
            {
                "구분": f"이웃 #{_rank} (행 {_idx})",
                "소득 (MedInc)": round(float(_r["MedInc"]), 2),
                "연식 (HouseAge)": int(_r["HouseAge"]),
                "인구수 (Population)": int(_r["Population"]),
                "집값 (MedHouseVal)": round(float(_r["MedHouseVal"]), 2),
            }
        )

    _inc_mae = float(np.mean(np.abs(housing_df.loc[_top_k, "MedInc"] - _q_row["MedInc"])))
    _val_mae = float(np.mean(np.abs(housing_df.loc[_top_k, "MedHouseVal"] - _q_row["MedHouseVal"])))

    _msg = (
        f"표준화 후 기준 동네와 이웃 8곳의 **소득 평균 오차 = `{_inc_mae:.2f}`**, **집값 평균 오차 = `{_val_mae:.2f}`**로 크게 줄었습니다!"
        if _mode == "scaled"
        else f"원본 스케일에서는 인구수(`Population`) 숫자만 비슷한 동네가 뽑혀, **소득 평균 오차 = `{_inc_mae:.2f}`**, **집값 평균 오차 = `{_val_mae:.2f}`**로 엉뚱한 동네가 섞입니다!"
    )

    mo.vstack(
        [
            mo.callout(mo.md(_msg), kind="success" if _mode == "scaled" else "warn"),
            _fig,
            mo.ui.table(pd.DataFrame(_rows), selection=None),
        ]
    )


@app.cell
def _(mo):
    mo.md(r"""
    ---
    ## 4. 🛠️ 하이브리드 코딩 미션 (직접 구현 2개)

    ### 미션 1: L1 · L2 · 코사인 거리 함수 `my_distances(a, b)` 구현

    `scipy.spatial.distance`나 `np.linalg.norm` 없이, **순수 NumPy 기본 산술 연산**(`np.abs`, `np.sum`, `np.sqrt`)만으로 3가지 거리를 한 번에 계산하는 함수를 구현하세요.

    - **L1 거리**: $\sum_i |a_i - b_i|$
    - **L2 거리**: $\sqrt{\sum_i (a_i - b_i)^2}$
    - **코사인 거리**: $1 - \frac{\sum_i a_i b_i}{\sqrt{\sum_i a_i^2} \cdot \sqrt{\sum_i b_i^2}}$ *(힌트: 부동소수점 오차로 코사인 유사도가 `1.0000000000000002`가 되는 걸 막으려면 `np.clip(cos_sim, -1.0, 1.0)`을 쓰면 깔끔합니다!)*
    """)


@app.cell
def _(np):
    def my_distances(a: np.ndarray, b: np.ndarray) -> dict[str, float]:
        """두 1차원 벡터 a, b 사이의 L1, L2, 코사인 거리를 계산합니다.

        Args:
            a: 1차원 실수 배열
            b: 1차원 실수 배열 (a와 같은 길이)

        Returns:
            {"l1": float, "l2": float, "cosine": float} 딕셔너리
        """
        a = np.asarray(a, dtype=np.float64)
        b = np.asarray(b, dtype=np.float64)
        # TODO: 순수 NumPy 기본 연산(np.abs, np.sum, np.sqrt)으로 l1, l2, cosine 거리를 구현하세요.
        raise NotImplementedError("미션 1: my_distances를 구현해 주세요!")

    return (my_distances,)


@app.cell
def _(mo, my_distances, np, scipy_dist):
    _cases = [
        ("같은 방향, 10배 스케일", np.array([10.0, 20.0]), np.array([100.0, 200.0])),
        ("직각 (90°)", np.array([3.0, 0.0]), np.array([0.0, 4.0])),
        ("정반대 방향 (180°)", np.array([1.0, 2.0, 3.0]), np.array([-1.0, -2.0, -3.0])),
        ("고차원 임의 벡터 (10D)", np.arange(1.0, 11.0), np.array([2.0, 1.0, 4.0, 3.0, 6.0, 5.0, 8.0, 7.0, 10.0, 9.0])),
    ]

    try:
        _rows = []
        _all_ok = True
        for _name, _a, _b in _cases:
            _got = my_distances(_a, _b)
            _exp = {
                "l1": float(scipy_dist.cityblock(_a, _b)),
                "l2": float(scipy_dist.euclidean(_a, _b)),
                "cosine": float(scipy_dist.cosine(_a, _b)),
            }
            _ok = all(
                np.isfinite(float(_got[k])) and np.allclose(float(_got[k]), _exp[k], atol=1e-10)
                for k in ("l1", "l2", "cosine")
            )
            _all_ok = _all_ok and _ok
            _rows.append(
                f"| {_name} | `L1={_got['l1']:.3f}, L2={_got['l2']:.3f}, cos={_got['cosine']:.4f}` | "
                f"`L1={_exp['l1']:.3f}, L2={_exp['l2']:.3f}, cos={_exp['cosine']:.4f}` | "
                f"{'✅ 통과' if _ok else '❌ 불일치'} |"
            )

        _table = (
            "| 테스트 케이스 | 내 구현 (`my_distances`) | 정답 (`scipy`) | 결과 |\n"
            "| :--- | :--- | :--- | :---: |\n"
            + "\n".join(_rows)
        )
        _res_1 = mo.callout(
            mo.md(
                ("**🎉 미션 1 통과!** L1·L2·코사인 거리가 모두 `scipy.spatial.distance`와 정확히 일치합니다.\n\n"
                 if _all_ok
                 else "**⚠️ 일부 테스트 실패** — 아래 표를 보고 공식을 다시 확인해 보세요.\n\n")
                + _table
            ),
            kind="success" if _all_ok else "danger",
        )
    except NotImplementedError:
        _res_1 = mo.callout(
            mo.md("⏳ **미션 1 대기 중** — 바로 위 셀의 `my_distances` `# TODO`를 채우고 실행해 주세요."),
            kind="warn",
        )
    except Exception as _e:
        _res_1 = mo.callout(
            mo.md(f"❌ **실행 오류**: `{type(_e).__name__}: {_e}`"),
            kind="danger",
        )

    _res_1


@app.cell
def _(mo):
    mo.md(r"""
    ---
    ### 미션 2: 최근접 이웃 검색기 `find_knn(X, query, k, metric)` 구현

    전체 데이터 행렬 `X` (크기 `N × D`)에서 기준 벡터 `query` (크기 `D`)와 거리가 가장 가까운 상위 `k`개의 **(인덱스 배열, 거리 배열)**을 오름차순으로 반환하는 k-NN 검색기를 직접 구현하세요.

    - **지원할 `metric`**: `"l1"`, `"l2"`, `"cosine"`
    - **구현 방식 선택**:
      - **입문 방식 (루프)**: 각 행 `X[i]`에 대해 미션 1의 `my_distances(X[i], query)[metric]`을 계산한 뒤 `np.argsort`로 상위 `k`개 추출
      - **도전 방식 (NumPy 벡터화)**: `axis=1` 브로드캐스팅으로 `for` 루프 없이 한 번에 계산! *(자동 채점기가 실행 시간(ms)도 같이 보여줍니다 — 루프 vs 벡터화 속도 차이를 직접 비교해 보세요!)*
    """)


@app.cell
def _(my_distances, np):
    def find_knn(
        X: np.ndarray,
        query: np.ndarray,
        k: int = 5,
        metric: str = "l2",
    ) -> tuple[np.ndarray, np.ndarray]:
        """X에서 query와 가장 가까운 k개 이웃의 (인덱스, 거리)를 오름차순으로 반환합니다.

        Args:
            X: (N, D) 2차원 실수 배열
            query: (D,) 1차원 실수 배열
            k: 반환할 이웃 수
            metric: "l1", "l2", "cosine" 중 하나

        Returns:
            (indices, distances): 각각 길이 k인 1차원 NumPy 배열
        """
        X = np.asarray(X, dtype=np.float64)
        query = np.asarray(query, dtype=np.float64)
        # TODO: metric("l1", "l2", "cosine")에 따라 모든 행과의 거리를 구하고
        #       거리가 작은 상위 k개의 (indices, distances)를 반환하세요.
        _ = my_distances  # 벡터화로 직접 구현할 경우 지워도 됩니다.
        raise NotImplementedError("미션 2: find_knn을 구현해 주세요!")

    return (find_knn,)


@app.cell
def _(find_knn, housing_df, mo, np, time):
    from sklearn.neighbors import NearestNeighbors

    _features = ["MedInc", "HouseAge", "AveRooms", "Population", "AveOccup", "MedHouseVal"]
    _X_raw = housing_df[_features].to_numpy(dtype=np.float64)[:2000]
    _X_std = (_X_raw - _X_raw.mean(axis=0)) / _X_raw.std(axis=0)
    _query = _X_std[42]
    _k = 5

    _metric_map = [("l1", "manhattan"), ("l2", "euclidean"), ("cosine", "cosine")]

    try:
        _rows = []
        _all_ok = True
        for _my_m, _sk_m in _metric_map:
            _t0 = time.perf_counter()
            _got_idx, _got_dist = find_knn(_X_std, _query, k=_k, metric=_my_m)
            _elapsed_ms = (time.perf_counter() - _t0) * 1000.0

            _got_idx = np.asarray(_got_idx)
            _got_dist = np.asarray(_got_dist, dtype=np.float64)

            _nn = NearestNeighbors(n_neighbors=_k, metric=_sk_m).fit(_X_std)
            _exp_dist, _exp_idx = _nn.kneighbors(_query.reshape(1, -1))
            _exp_idx = _exp_idx[0]
            _exp_dist = _exp_dist[0]

            _ok = bool(
                len(_got_idx) == _k
                and np.array_equal(_got_idx, _exp_idx)
                and np.allclose(_got_dist, _exp_dist, atol=1e-8)
            )
            _all_ok = _all_ok and _ok
            _rows.append(
                f"| `{_my_m}` | `{_got_idx.tolist()}` | `{_exp_idx.tolist()}` | "
                f"`{_elapsed_ms:.2f} ms` | {'✅ 통과' if _ok else '❌ 불일치'} |"
            )

        _table = (
            "| Metric | 내 구현 Top-5 인덱스 | 정답 (`sklearn`) | 실행 시간 (2,000행) | 결과 |\n"
            "| :---: | :--- | :--- | :---: | :---: |\n"
            + "\n".join(_rows)
        )
        _res_2 = mo.callout(
            mo.md(
                ("**🎉 미션 2 통과!** L1·L2·코사인 모두 `scikit-learn`의 `NearestNeighbors`와 완전히 일치합니다.\n\n"
                 if _all_ok
                 else "**⚠️ 일부 테스트 실패** — 오름차순 정렬 여부와 `metric`별 수식을 다시 확인해 보세요.\n\n")
                + _table
            ),
            kind="success" if _all_ok else "danger",
        )
    except NotImplementedError:
        _res_2 = mo.callout(
            mo.md("⏳ **미션 2 대기 중** — 바로 위 셀의 `find_knn` `# TODO`를 채우고 실행해 주세요."),
            kind="warn",
        )
    except Exception as _e:
        _res_2 = mo.callout(
            mo.md(f"❌ **실행 오류**: `{type(_e).__name__}: {_e}`"),
            kind="danger",
        )

    _res_2


@app.cell
def _(find_knn, housing_df, mo, np, plt, preset_dropdown):
    _features = ["MedInc", "HouseAge", "AveRooms", "Population", "AveOccup", "MedHouseVal"]
    _X_raw = housing_df[_features].to_numpy(dtype=np.float64)
    _X_std = (_X_raw - _X_raw.mean(axis=0)) / _X_raw.std(axis=0)
    _q_idx = int(preset_dropdown.value)
    _query = _X_std[_q_idx]

    try:
        _fig, _axes = plt.subplots(1, 3, figsize=(12.5, 4.0), sharex=True, sharey=True)
        _specs = [
            ("l1", "L1 (맨해튼)", "#f97316"),
            ("l2", "L2 (유클리드)", "#10b981"),
            ("cosine", "Cosine (방향 유사)", "#6366f1"),
        ]
        for _ax, (_m, _title, _color) in zip(_axes, _specs):
            _idx, _ = find_knn(_X_std, _query, k=11, metric=_m)
            _neighbors = [int(i) for i in _idx if int(i) != _q_idx][:10]

            _ax.scatter(housing_df["Longitude"], housing_df["Latitude"], s=2, alpha=0.12, color="#94a3b8")
            _ax.scatter(
                housing_df.loc[_neighbors, "Longitude"],
                housing_df.loc[_neighbors, "Latitude"],
                s=55,
                color=_color,
                edgecolor="#111827",
                linewidth=0.6,
                zorder=4,
            )
            _ax.scatter(
                [housing_df.loc[_q_idx, "Longitude"]],
                [housing_df.loc[_q_idx, "Latitude"]],
                s=130,
                marker="*",
                color="#e11d48",
                zorder=5,
            )
            _ax.set_title(f"{_title} Top-10")
            _ax.set_xlabel("경도")
            _ax.grid(True, alpha=0.2)
        _axes[0].set_ylabel("위도")
        plt.tight_layout()
        _bonus = mo.vstack(
            [
                mo.md("### 🗺️ 보너스: 내가 구현한 `find_knn`으로 비교하는 L1 vs L2 vs 코사인 이웃 (전체 20,640행)"),
                _fig,
            ]
        )
    except NotImplementedError:
        _bonus = mo.callout(
            mo.md("🗺️ 미션 2(`find_knn`)를 완성하면 이곳에 **전체 20,640행 기준 L1 · L2 · 코사인 Top-10 비교 지도**가 자동으로 나타납니다!"),
            kind="info",
        )
    except Exception as _e:
        _bonus = mo.callout(mo.md(f"보너스 지도 대기 중 (`{_e}`)"), kind="warn")

    _bonus


@app.cell
def _(mo):
    mo.md(r"""
    ---
    ## 5. 🎓 마무리 이해 체크 (면접 구두 설명 수준)

    미션 1·2를 모두 통과하셨다면, 아래 3가지 질문에 스스로 1~2문장씩 답해 보세요!

    - **🟢 Q1.** `📐 기초 기하 › 유클리드 거리와 코사인 거리 (Euclidean vs Cosine Distance)`
      문서 임베딩이나 유저 구매 이력 비교에서 L2 거리 대신 **코사인 거리**를 자주 쓰는 이유는 무엇인가요? `(10, 20)`과 `(100, 200)` 숫자로 설명해 보세요.
    - **🟢 Q2.** `📐 기초 기하 › 맨해튼 거리와 이상치 민감도 (L1 vs L2 Norm)`
      피처 5개 중 4개는 차이가 `0`이고 1개만 차이가 `10`인 경우 vs 5개 모두 차이가 `2`인 경우를 비교할 때, L1 거리와 L2 거리는 어떤 차이를 보이나요?
    - **🟢 Q3.** `📐 데이터 전처리 › 거리 기반 모델과 피처 스케일링 (Feature Scaling for Distance Metrics)`
      k-NN이나 K-Means처럼 거리를 계산하는 모델에서 피처 스케일링(표준화)을 빼먹으면 왜 결과가 망가지나요? California Housing의 `Population`과 `MedInc` 예시로 설명해 보세요.

    👉 **다 끝나시면 채팅으로 "Step 0-2 완료!"라고 알려주세요.** 구현 코드를 리뷰하고 `step-0-2-done` 태그 안내 후 **Step 0-3 (경우의 수·생일 역설·몬티 홀)**으로 넘어갑니다!
    """)


if __name__ == "__main__":
    app.run()
