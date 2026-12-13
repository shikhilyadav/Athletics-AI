# ATHLETIX AI — Complete Code Quality & Functionality Audit

**Audit Type**: Read-Only Comprehensive Audit (Repairs Subsequently Implemented & Verified in `reports/repair_implementation_report.md`)  
**Date**: December 13, 2026  
**Codebase Scope**: 44 Python files (`src/` and `tests/`), 7 Dashboard Views, 5 Processed Parquet Datasets, 8 Saved Model Artifacts, Git History  
**Test Baseline**: `python -m pytest tests/ -v` — **12 / 12 PASSED** | `compileall -W error::SyntaxWarning` — **0 Warnings**  

---

## 1. Executive Summary

The ATHLETIX AI codebase is architecturally well-separated (`src/data/`, `src/features/`, `src/models/`, `src/dashboard/`) and runs within a light **6.85 MB** memory footprint across all 5 cached Parquet datasets, making it well suited for an 8 GB RAM laptop. Recent regression repairs restored the sidebar toggle header and fixed mid-script `st.session_state["nav_selection"]` crashes on Research Overview buttons.

However, this deep audit uncovered **1 Critical** (scientific data integrity in a sprint chart), **4 Major**, and **6 Minor** issues across UI HTML structure, interactive 3D controls, Python 3.14 deprecation/syntax warnings, unused helpers, and dependency version bounds.

---

## 2. Critical Errors

| ID | Location | Issue | Impact |
|---|---|---|---|
| **C-1** | `src/dashboard/charts.py` (`plot_sprint_velocity_interactive`, lines 594–608) | **Simulated Telemetry Labeled as Observed 10 Hz Data**: Uses `np.random.seed(42)` + `np.random.normal(0, 0.08, ...)` around the fitted mono-exponential curve and labels the trace `"Observed (10 Hz)"`. | Violates the project's strict scientific-integrity rule (*"Do not fabricate player statistics"*). Viewers see synthetic Gaussian noise presented as real 10 Hz RFID sensor frames. |

---

## 3. Major Errors

| ID | Location | Issue | Impact |
|---|---|---|---|
| **M-1** | `src/dashboard/views/biomechanical_lab.py` (Tab 5, lines 674–716) & `src/dashboard/charts.py` (`plot_3d_motion_analysis`, line 1043) | **3D Timeline Slider Disconnected from 3D Plot**: `bio_timeline_slider` (`0.0s–5.0s`) and `bio_playback_spd` update the caption text only; `plot_3d_motion_analysis()` does not accept `frame_sec` or `playback_spd` and renders a static wireframe using legacy `#C8F45A` lime. | **PARTIALLY WORKING** control — scrubbing the timeline does not animate or update the 3D kinematic pose. |
| **M-2** | `src/dashboard/views/prospect_explorer.py`, `model_performance.py`, `athletic_alpha.py`, `comparison_studio.py`, `methodology.py` | **Broken Cross-Widget HTML Card Wrappers**: `st.markdown('<div class="athletix-card">', unsafe_allow_html=True)` followed by `st.plotly_chart(...)` / `st.dataframe(...)` and `st.markdown('</div>', unsafe_allow_html=True)`. In Streamlit, each `st.markdown` renders in an isolated `stElementContainer`; browsers auto-close the `<div>` before the chart/table, leaving empty styled boxes above charts. In `prospect_explorer.py`, this also leaves an unmatched orphan `</div>` (`<div=2`, `</div>=3`, diff `-1`). | Visual container mismatch and invalid HTML nesting. |
| **M-3** | `src/dashboard/views/comparison_studio.py` (lines 87–108) | **Widget Default + Session-State Conflict Warning**: `comp_p1_sel` and `comp_p2_sel` pass `index=default_p1_idx` while `_swap_athletes` also sets `st.session_state["comp_p1_sel"]`. Streamlit logs `The widget with key "comp_p1_sel" was created with a default value but also had its value set via the Session State API`. | Emits runtime warnings on every swap; fragile across future Streamlit upgrades. |
| **M-4** | All 7 views (`54` total occurrences) | **`use_container_width` Deprecation**: `use_container_width=True` is used 54 times across `athletic_alpha.py` (6), `biomechanical_lab.py` (12), `comparison_studio.py` (4), `methodology.py` (5), `model_performance.py` (13), `overview.py` (12), and `prospect_explorer.py` (2). Deprecated for removal after `2025-12-31`. | Floods logs with deprecation warnings and will break on newer Streamlit releases. |

---

## 4. Minor Errors

| ID | Location | Issue |
|---|---|---|
| **m-1** | `src/features/generate_phase2_reports.py:119,205` & `src/models/generate_phase3_reports.py:33` | Python 3.14 `SyntaxWarning: "\g" is an invalid escape sequence` in LaTeX docstrings/strings (`\ge`). |
| **m-2** | `src/dashboard/components.py` & `src/dashboard/metrics.py` | 4 unused public functions: `render_chart_container`, `render_card_header`, `render_feature_card`, `get_tier_color`. |
| **m-3** | `src/data/dataset_audit.py:151`, `src/features/kinematics.py:100`, `src/models/explainability.py:38,81` | 4 broad `except Exception` blocks that can mask unexpected failures during pipeline runs. |
| **m-4** | `requirements.txt` | Upper-bound pins (`numpy<2.0.0`, `plotly<6.0.0`) conflict with the active Python 3.14 environment if a clean install is attempted. |
| **m-5** | `data/raw/` subdirectories (`combine_tracking/`, `combine_traditional/`, `context/`, `nfl_ngs_tracking/`) | 4 placeholder subdirectories containing 1 item each alongside the flat CSVs in `data/raw/`. |
| **m-6** | `src/dashboard/charts.py` (`plot_3d_motion_analysis`) | Uses legacy neon lime `#C8F45A` instead of Design 2 Cyan `#22D3EE` / Electric Blue `#38BDF8`. |

---

## 5. Functionality Testing Checklist (All 7 Pages)

### Page 1: Research Overview (`src/dashboard/views/overview.py`)
| Element | Classification | Evidence |
|---|---|---|
| Sidebar 7-page radio (`nav_selection`) | **WORKING** | Verified visible (`280px`) and routing all 7 pages in live Chrome CDP (`0` alerts). |
| Hero buttons (`Explore Prospects ➔`, `Biomechanical Lab ⚡`) | **WORKING** | Verified `on_click` callbacks route cleanly in live Chrome CDP. |
| 6 KPI Cards + Action Buttons (`510`, `156`, `149`, `51`, `6,310`, `3.66M`) | **WORKING** | All 6 verified via live Chrome CDP clicks and `AppTest` with exact counts. |
| Route Separation (`N=51`) & Tracking Frames (`3.66M`) drilldowns | **WORKING** | Verified `51` players / `9,393` plays and `156` tracked / `3,665,443` raw frames + Close buttons. |
| Cohort Performance Trend (`R²` / `RMSE` radio) | **WORKING** | Verified dynamic chart switch via `AppTest`. |
| Model Architecture Comparison & Key Research Findings | **WORKING** | Verified clean HTML rendering (`0` raw tags). |
| Feature Card Launch Buttons (`Bio Lab`, `Comparison`, `Model Lab`) | **WORKING** | Verified `on_click` navigation in live Chrome CDP. |

### Page 2: Prospect Explorer (`src/dashboard/views/prospect_explorer.py`)
| Element | Classification | Evidence |
|---|---|---|
| Search input (`prospect_search`) | **WORKING** | Verified filtering (`"Flowers"`) via `AppTest`. |
| Position, Cohort (`510`/`156`/`149`/`354`), Draft filters | **WORKING** | Verified exact filtered counts (`510`, `156`, `149`). |
| Reset Filters button (`reset_prospect_filters`) | **WORKING** | Runs before widgets; clears filter keys cleanly. |
| Export Filtered Roster CSV (`download_filtered_roster`) | **WORKING** | Bound to `filtered_df.to_csv(index=False)`. |
| Deep-Dive Prospect Selector & 3-Pillar Dossier | **WORKING** | Verified `fmt_dist_in` null handling; minor orphan `</div>` in container markup (`M-2`). |

### Page 3: Model Performance (`src/dashboard/views/model_performance.py`)
| Element | Classification | Evidence |
|---|---|---|
| Tabs (`Nested CV`, `Phase 3 Baseline`, `Multicollinearity & Weights`) | **WORKING** | All 3 tabs render saved CSVs (`nested_cv_model_metrics.csv`, `oof_predictions.csv`, `vif_analysis.csv`, `feature_importance.csv`). |
| OOF Model 1 & Model 2 Selectors (`sel_m1_view`, `sel_m2_view`) | **WORKING** | Verified dynamic switching via `AppTest`. |
| Nested CV & OOF CSV Download Buttons | **WORKING** | Bound to `nested_metrics` and `oof_df`. |

### Page 4: Athletic Alpha (`src/dashboard/views/athletic_alpha.py`)
| Element | Classification | Evidence |
|---|---|---|
| Search, Position, Tier filters & Reset button | **WORKING** | Verified position filtering (`WR`) via `AppTest`. |
| Export Alpha Residuals CSV (`dl_alpha_csv`) | **WORKING** | Bound to `alpha_df` (`149` rows, exact `y - y_hat` match). |
| Deep-Dive Prospect Residual Inspector expander | **WORKING** | Displays `y`, `y_hat`, residual, and Z-score from `athletic_alpha_residuals.csv`. |

### Page 5: Biomechanical Lab (`src/dashboard/views/biomechanical_lab.py`)
| Element | Classification | Evidence |
|---|---|---|
| Combine Drill Trials Explorer (`6,310` trials) | **WORKING** | Verified `FORTY_YARD_DASH` filter and `6,310` count. |
| Sprint Intelligence selector & curve | **PARTIALLY WORKING** | Prospect selector works (`A.T. Perry`), but chart simulates `"Observed (10 Hz)"` points (`C-1`). |
| Change of Direction selector, charts & CSV export | **WORKING** | Verified via `AppTest` (`cod_prospect_select`). |
| Acceleration & Deceleration selector, charts & CSV export | **WORKING** | Verified via `AppTest` (`accel_prospect_select`). |
| Player Analysis position filter, selector, radar & missing handling | **WORKING** | Missing metrics shown as `Unavailable`/`N/A`. |
| 3D Motion Analysis layers & timeline slider | **PARTIALLY WORKING** | Layer checkboxes work; timeline slider (`bio_timeline_slider`) updates caption only, not the 3D figure (`M-1`). |

### Page 6: Player Comparison Studio (`src/dashboard/views/comparison_studio.py`)
| Element | Classification | Evidence |
|---|---|---|
| Position filter & Reset Matchup button | **WORKING** | Verified position filtering (`WR`) via `AppTest`. |
| Athlete 1 & Athlete 2 selectors + Swap button (`swap_athletes_btn`) | **WORKING** | Verified `Will Anderson <-> Lukas Van Ness` swap via `on_click`; logs benign default-value warning (`M-3`). |
| Radar Overlay, Delta Table, Sprint Curve Overlay, CSV Export | **WORKING** | Verified all 4 render with real metrics. |

### Page 7: Research Methodology (`src/dashboard/views/methodology.py`)
| Element | Classification | Evidence |
|---|---|---|
| 4 Tabs (`Dataset Inventory`, `CV & Bootstrap`, `FDR Control`, `Lineage`) | **WORKING** | Verified against `actual_dataset_inventory.csv` and `fdr_corrected_correlations.csv`. |
| Dataset Inventory & FDR CSV Export Buttons | **WORKING** | Bound to `inv_df` and `fdr_df`. |

---

## 6. Performance & 8 GB RAM Audit

- **Cached Data Footprint**: `combine_player_master` (`0.24 MB`), `combine_kinematic_features` (`1.67 MB`), `combine_cod_features` (`1.26 MB`), `game_tracking_features_2023` (`0.01 MB`), `player_play_features` (`3.67 MB`) = **6.85 MB total** in memory.
- **Caching**: All 13 loaders in `src/dashboard/data_loader.py` use `@st.cache_data(show_spinner=False)`.
- **Chart Sampling**: `plot_cod_interactive_scatter` caps background points at `1,500` (`sample(n=min(len(df), 1500), random_state=42)`), keeping browser WebGL/SVG rendering fast.
- **Optimization Opportunity**: `overview.py` merges and aggregates `player_play_features.parquet` (`50,462` rows) only when the Route Separation drilldown is open; `biomechanical_lab.py` merges `6,310` trials on every rerun when the Drill Explorer is expanded (fast ~15ms, but could be cached).

---

## 7. Git & Change History Analysis

- `7029915`: Redesigned Overview & Biomechanical Lab to Design 2; introduced `use_container_width=True` and multi-line HTML blocks.
- `2c79957`: Added interactive controls/exports across 7 views; introduced mid-script `st.session_state["nav_selection"] = ...` mutations on Overview buttons and `swap_athletes_btn` (fixed in `84c2283`).
- `84c2283`: Fixed `comparison_studio.py` swap callback and added data reconciliation report.
- **Recent uncommitted working-tree repairs**: Removed `#MainMenu, footer, header { display: none !important; }` (which had hidden the sidebar expand button), replaced `.kpi-interactive-card` absolute CSS overlays with visible `st.button` controls, and converted Overview navigation buttons to `on_click` callbacks.

---

## 8. File-by-File Modification Plan (Pending User Approval)

| Priority | File | Proposed Fix | Risk |
|---|---|---|---|
| **P0** | `src/dashboard/charts.py` | Replace simulated `"Observed (10 Hz)"` Gaussian noise in `plot_sprint_velocity_interactive` with either real pre-extracted 10 Hz sprint traces or clearly labeled `"Modeled Curve Samples"` (never claim simulated points are observed sensor frames). Update `plot_3d_motion_analysis` to accept `frame_sec` and use Design 2 `#22D3EE` Cyan. | Low (isolated to 2 chart functions) |
| **P1** | `src/dashboard/views/biomechanical_lab.py` | Pass `frame_sec` into `plot_3d_motion_analysis(frame_sec=frame_sec, ...)` so the 3D timeline slider updates the pose/marker. | Low |
| **P1** | `src/dashboard/views/prospect_explorer.py` | Remove orphan `</div>` and replace split `<div class="dark-card">` / `</div>` pairs with `st.container(border=True)` across views. | Low |
| **P2** | `src/dashboard/views/comparison_studio.py` | Initialize `comp_p1_sel` / `comp_p2_sel` in `st.session_state` before `st.selectbox` and omit `index=` when key is present to eliminate the session-state warning. | Low |
| **P2** | All 7 view files (`src/dashboard/views/*.py`) | Replace `use_container_width=True` (`54` occurrences) with `width='stretch'` for post-2025 Streamlit compatibility. | Low |
| **P3** | `src/features/generate_phase2_reports.py`, `src/models/generate_phase3_reports.py` | Prefix LaTeX strings with `r"""` to eliminate Python 3.14 `SyntaxWarning` (`\g`). | Very Low |
| **P3** | `src/dashboard/components.py`, `src/dashboard/metrics.py` | Remove or archive the 4 unused public functions after verifying no external scripts import them. | Very Low |

---

## 9. Risks of Changing Existing Code

1. **Streamlit `width='stretch'` migration**: Verify exact Streamlit version (`>= 1.42`) supports `width='stretch'` on both `st.dataframe` and `st.plotly_chart` before bulk-replacing `use_container_width=True`.
2. **Container refactoring (`st.container(border=True)`)**: Replacing `st.markdown('<div class="athletix-card">')` across all 7 views alters card padding/borders; visual regression screenshots should be re-captured after any container change.
3. **Sprint curve data**: If real 10 Hz sprint traces are added to `plot_sprint_velocity_interactive`, they must be pre-extracted into a small Parquet artifact rather than reading the `83.8 MB` `combine_tracking.csv` at dashboard runtime.

---

## 10. Current Test Results

- `python -m pytest tests/ -v`: **12 / 12 PASSED** in `9.76s`.
- Live Chrome CDP (`http://localhost:8501`): Sidebar (`280px`), 7-page routing, 5 Overview navigation buttons, and 6 KPI action buttons all verified working with `0` runtime alerts.
