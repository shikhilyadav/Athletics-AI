# ATHLETIX AI — UI Regression Repair Report

**Date**: December 13, 2026  
**Backup Branch**: `backup/pre-regression-repair`  
**Status**: Sidebar Restored | All Buttons & KPI Controls Working | 12/12 Automated Tests Passing  

---

## 1. Root Causes Identified

### A. Root Cause of Missing / Unrecoverable Sidebar
In `src/dashboard/components.py`, the global CSS rule:
```css
#MainMenu, footer, header {
    visibility: hidden !important;
    display: none !important;
}
```
completely hid Streamlit's `<header>` (`header[data-testid="stHeader"]`), which houses Streamlit's sidebar collapse/expand control (`[data-testid="stExpandSidebarButton"]` / `[data-testid="stSidebarCollapsedControl"]`). Whenever the sidebar collapsed (or on narrower laptop viewports), the toggle button was hidden from the DOM, leaving the user unable to restore the 7-page sidebar.

### B. Root Cause of Broken Buttons & CSS Overlay Interference
1. **Mid-Script Session-State Mutation (`src/dashboard/views/overview.py`)**:
   Five navigation buttons (`hero_explore_btn`, `hero_bio_btn`, `nav_btn_bio`, `nav_btn_comp`, `nav_btn_model`) mutated `st.session_state["nav_selection"]` inside `if st.button(...):` **after** `st.sidebar.radio(..., key="nav_selection")` had already been instantiated in `src/dashboard/app.py`, raising `StreamlitWidgetAlreadyInstantiatedError`.
2. **Brittle Absolute CSS Overlays (`src/dashboard/components.py`)**:
   The earlier `.kpi-interactive-card` implementation used `position: absolute; inset: 0; opacity: 0;` over `stColumn` elements. This relied on fragile DOM nesting selectors (`:has()` + child selectors) that initially anchored to the outer container and intercepted clicks.

---

## 2. Repairs & Reverted Changes

1. **Backup Created**: Created `backup/pre-regression-repair` branch from `HEAD` before applying repairs.
2. **Restored Sidebar Header Toggle (`src/dashboard/components.py`)**:
   - Replaced `header { display: none !important; }` with `header[data-testid="stHeader"] { background: transparent !important; }` while hiding only `#MainMenu, footer, [data-testid="stDecoration"]` and `[data-testid="stToolbar"]`, preserving the sidebar expand/collapse button.
3. **Removed Absolute/Transparent CSS Overlays (`src/dashboard/components.py`, `src/dashboard/views/overview.py`)**:
   - Reverted all `.kpi-interactive-card` `position: absolute` / `opacity: 0` overlay CSS rules.
   - Replaced the invisible overlays with visible, Design 2-styled Streamlit `st.button` controls directly below each KPI card (`View All 510 ↗`, `View 156 ↗`, `View 149 ↗`, `Inspect 51 ↗`, `Explore 6,310 ↗`, `Coverage 3.66M ↗`).
4. **Fixed Broken Button Callbacks (`src/dashboard/views/overview.py`)**:
   - Converted `hero_explore_btn`, `hero_bio_btn`, `nav_btn_bio`, `nav_btn_comp`, and `nav_btn_model` to use `on_click=_nav_to_page` callbacks so `st.session_state["nav_selection"]` updates before widget instantiation.

---

## 3. Features Tested (Live Chrome CDP + Pytest)

| Feature Category | Items Tested | Result |
|---|---|---|
| **Sidebar Navigation (7 Pages)** | `Research Overview`, `Prospect Explorer`, `Model Performance`, `Athletic Alpha`, `Biomechanical Lab`, `Player Comparison`, `Research Methodology` | **7 / 7 WORKING** (`visible: True`, `width: 280px`, `alerts=0`) |
| **Overview Action Buttons** | `Explore Prospects ➔`, `Biomechanical Lab ⚡`, `Launch Biomechanical Lab ➔`, `Launch Comparison Studio ➔`, `Launch Model Performance ➔` | **5 / 5 WORKING** (`arrived=True`) |
| **Overview KPI Buttons** | `View All 510 ↗`, `View 156 ↗`, `View 149 ↗`, `Inspect 51 ↗`, `Explore 6,310 ↗`, `Coverage 3.66M ↗` | **6 / 6 WORKING** (`verified=True`) |
| **Automated Test Suite (`pytest`)** | `tests/test_dashboard.py` (6/6) + `tests/test_features.py` (6/6) | **12 / 12 PASSED** (`9.81s`) |

- **Total Features Tested**: 18 live browser interactions + 12 automated pytest tests
- **Working**: 18 / 18 live interactions, 12 / 12 pytest tests
- **Broken**: 0

---

## 4. Files Modified

1. `src/dashboard/components.py` — Restored header sidebar toggle accessibility, removed `.kpi-interactive-card` absolute/opacity overlays, added Design 2 `div.stButton > button` styling.
2. `src/dashboard/views/overview.py` — Converted all 5 navigation buttons to `on_click` callbacks and replaced overlay KPI buttons with visible, accessible Streamlit buttons.

---

## 5. Remaining Issues

- **Streamlit `use_container_width` Deprecation Warning**: Existing views still pass `use_container_width=True` (scheduled for removal after `2025-12-31` in favor of `width='stretch'`); functionality is unaffected.
