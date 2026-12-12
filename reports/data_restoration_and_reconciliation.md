# ATHLETIX AI — Processed Data Restoration & Project Reconciliation Report

**Date**: December 12, 2026  
**Scope**: Raw Dataset Verification, Processed Parquet Integrity Audit, Feature Pipeline Reconciliation, and Live Dashboard Validation  
**Status**: All 5 Processed Parquet Datasets Verified Intact | 0 Missing Files | 12/12 Automated Tests Passing  

---

## 1. Executive Summary

An end-to-end inspection of `data/raw/`, `data/processed/`, `models/saved/`, `src/features/`, `src/data/`, and `reports/` confirmed that **all 7 original raw CSV datasets** and **all 5 processed Parquet datasets** are already present on disk and match the historical Phase 2 specifications (`reports/feature_engineering_report.md` and `reports/feature_quality_report.md`) down to the exact row counts, column counts, and byte sizes.

In accordance with the project preservation policy (*"Do not overwrite existing valid outputs without first validating and backing them up"*), no existing Parquet files were overwritten or regenerated. Instead, all 5 processed datasets underwent schema, primary-key, cross-table identifier, physical plausibility, and model-artifact reconciliation checks. During live interactive widget testing of the dashboard, one session-state bug was uncovered and repaired in `src/dashboard/views/comparison_studio.py` (`StreamlitWidgetAlreadyInstantiatedError` on the `"⇄ Swap"` button callback).

---

## 2. Original Raw Datasets Found (`data/raw/`)

All 7 expected competition and context CSV files are present in `data/raw/`:

| Filename | File Size (Bytes) | Role in Pipeline |
|---|---:|---|
| `combine_results.csv` | 41,020 | Traditional NFL Combine anthropometric & drill results (510 prospects) |
| `combine_tracking.csv` | 83,788,174 | 10 Hz RFID Combine drill tracking telemetry (431,094 player frames) |
| `game_tracking_2023.csv` | 335,463,637 | 2023 NFL regular-season 10 Hz tracking telemetry (3,665,443 frames) |
| `games.csv` | 43,174 | 2023 NFL game metadata |
| `player_career_successes.csv` | 13,801 | Career outcome context |
| `player_play.csv` | 146,879,042 | Play-by-play player participation & context (314,197 plays) |
| `players.csv` | 47,301 | Master player identity & draft metadata |

---

## 3. Processed Datasets Inventory & Schema Validation (`data/processed/`)

All 5 required processed Parquet files were found intact; **0 files were missing** and **0 files needed regeneration**:

| Processed Parquet File | Expected Rows | Actual Rows | Columns | File Size (Bytes) | Primary Key(s) | Duplicate Keys | Unique `nfl_id` | Null `nfl_id` | Total Null Cells |
|---|---:|---:|---:|---:|---|---:|---:|---:|---:|
| `combine_player_master.parquet` | 510 | **510** | 48 | 85,348 | `nfl_id` | 0 | 510 | 0 | 4,424 |
| `combine_kinematic_features.parquet` | 6,310 | **6,310** | 23 | 310,764 | `(nfl_id, event_id)` | 0 | 510 | 0 | 16,236 |
| `combine_cod_features.parquet` | 6,310 | **6,310** | 18 | 227,338 | `(nfl_id, event_id)` | 0 | 510 | 0 | 20,808 |
| `game_tracking_features_2023.parquet` | 156 | **156** | 14 | 13,838 | `nfl_id` | 0 | 156 | 0 | 0 |
| `player_play_features.parquet` | 50,462 | **50,462** | 17 | 1,071,182 | `(game_id, play_id, nfl_id)` | 0 | 156 | 0 | 283,404 |

### Column Schemas Verified

- **`combine_player_master.parquet` (48 cols)**: `nfl_id`, `display_name`, `draft_year`, `nfl_position`, `birth_date`, `college_name`, `college_conference`, `draft_round`, `draft_pick_within_round`, `draft_overall_pick`, `combine_position`, `combine_height`, `combine_weight`, `hand_size`, `arm_length`, `wing_span`, `ten_yd_split`, `forty`, `vertical`, `broad_jump`, `three_cone`, `short_shuttle`, `bench_reps`, `ngs_athleticism_score`, `ngs_college_production_score`, `ngs_final_score`, `combine_max_speed`, `combine_mean_speed`, `combine_max_accel`, `combine_initial_accel_mean`, `combine_burst_latency_mean`, `combine_mean_pos_jerk`, `combine_max_decel`, `forty_curve_vmax`, `forty_curve_tau`, `forty_curve_r2`, `combine_mean_cod_apex_speed`, `combine_mean_speed_preservation_ratio`, `combine_peak_angular_velocity`, `combine_mean_turning_efficiency`, `game_speed_p95`, `game_speed_p99`, `game_speed_max`, `game_speed_variability`, `high_speed_running_fraction`, `verified_scrimmage_snaps`, `is_eligible_50_snaps`, `game_target_cohort_status`.
- **`combine_kinematic_features.parquet` (23 cols)**: `nfl_id`, `draft_year`, `event_id`, `drill_type`, `drill_name`, `attempt`, `v_max`, `v_mean`, `a_init`, `a_max`, `a_var`, `t_v_max`, `t_reach_90_vmax`, `burst_latency`, `mean_pos_jerk`, `max_decel`, `mean_decel`, `decel_fraction`, `trial_duration_sec`, `curve_vmax`, `curve_tau`, `curve_r2`, `curve_fit_status`.
- **`combine_cod_features.parquet` (18 cols)**: `nfl_id`, `draft_year`, `event_id`, `drill_type`, `drill_name`, `attempt`, `num_detected_turns`, `mean_entry_speed`, `mean_apex_speed`, `min_apex_speed`, `mean_exit_speed`, `mean_speed_preservation_ratio`, `mean_turn_magnitude_deg`, `total_turn_magnitude_deg`, `peak_angular_velocity_deg_s`, `mean_angular_velocity_deg_s`, `movement_consistency_std`, `turning_efficiency_index`.
- **`game_tracking_features_2023.parquet` (14 cols)**: `nfl_id`, `active_movement_frames`, `game_speed_p95`, `game_speed_p99`, `game_speed_max`, `game_speed_mean`, `game_speed_variability`, `game_accel_p95`, `game_accel_max`, `high_speed_running_fraction`, `total_distance_traveled_yds`, `verified_scrimmage_snaps`, `games_with_snaps`, `is_eligible_50_snaps`.
- **`player_play_features.parquet` (17 cols)**: `game_id`, `play_id`, `nfl_id`, `team_abbr`, `lined_up_position`, `separation_at_pass_forward`, `player_get_off`, `time_to_pressure`, `yards_after_catch`, `rec_yards`, `rush_yards`, `play_nullified_by_penalty`, `play_max_speed`, `play_mean_speed`, `play_total_distance`, `play_max_accel`, `play_tracked_frames`.

### Cross-Table Identifier & Model Artifact Reconciliation
- `combine_kinematic_features.nfl_id` $\subseteq$ `combine_player_master.nfl_id`: **True** (510 / 510)
- `combine_cod_features.nfl_id` $\subseteq$ `combine_player_master.nfl_id`: **True** (510 / 510)
- `game_tracking_features_2023.nfl_id` $\subseteq$ `combine_player_master.nfl_id`: **True** (156 / 510)
- `player_play_features.nfl_id` $\subseteq$ `game_tracking_features_2023.nfl_id`: **True** (156 / 156)
- `oof_predictions.nfl_id` $\subseteq$ `combine_player_master.nfl_id`: **True** (149 / 510)
- `athletic_alpha_residuals.nfl_id == oof_predictions.nfl_id`: **True** (exact 149-player match)
- Eligible prospects ($\ge 50$ verified scrimmage snaps) in both `combine_player_master` and `game_tracking_features_2023`: **149**
- **Athletic Alpha vs. Saved OOF Model A Reconciliation**:
  - Max absolute difference (`actual_game_speed_p95` vs `oof_predictions.game_speed_p95`): `0.000000e+00`
  - Max absolute difference (`expected_traditional_game_speed_p95` vs `oof_pred_Model_A_Ridge_Traditional`): `0.000000e+00`
  - Max absolute difference (`athletic_alpha_raw` vs $y - \hat{y}_{\text{Model A}}$): `1.026956e-15` (IEEE-754 floating-point machine epsilon)

### Physical Plausibility & Null Integrity
- `combine_kinematic_features`: `v_max` mean = `7.94 yd/s`, max = `11.85 yd/s` (all $< 12.0\text{ yd/s}$, confirming ball points excluded); `a_max` mean = `5.94 yd/s²`, max = `10.72 yd/s²`; `curve_fit_status` = `898` `SUCCESS` (straight-line sprint trials) and `5,412` `NOT_APPLICABLE_NON_SPRINT_DRILL` (nulls preserved on non-sprints).
- `combine_cod_features`: `mean_speed_preservation_ratio` strictly in `[0.015, 1.000]`; nulls preserved for trials without detected turns.
- `game_tracking_features_2023`: `0` null cells across all `156` rows; `game_speed_p95` mean = `6.37 yd/s`.

---

## 4. Dashboard & Interactive Control Validation

### Automated Test Suite (`python -m pytest tests/ -v`)
- **Result**: **12 / 12 PASSED** (`test_dashboard.py` 6/6, `test_features.py` 6/6).

### Data Loaders & Chart Generation
All 13 cached loaders in `src/dashboard/data_loader.py` returned verified schemas and row counts (`510`, `6,310`, `6,310`, `156`, `50,462`, `149`, `149`, `6`, `3`, `11`, `23`, `11`, `7`).  
All 9 interactive player/alpha Plotly figures (`plot_sprint_velocity_interactive`, `plot_acceleration_profile`, `plot_cod_velocity_transitions`, `plot_cod_interactive_scatter`, `plot_biomechanical_profile_radar`, `plot_radar_comparison`, `plot_sprint_curve_overlay`, `plot_alpha_scatter`, `plot_alpha_position_box`) rendered with populated traces for selected prospects (`Will Anderson` vs `Lukas Van Ness`).

### Interactive Widget & Callback Testing (`AppTest`)
- **Research Overview**: `overview_trend_metric` radio toggle (`R²` ↔ `RMSE`) executed with 0 exceptions.
- **Prospect Explorer**: Search input filtering (`"Flowers"`) executed with 0 exceptions.
- **Biomechanical Lab**: `sprint_prospect_select` selection change (`A.T. Perry (WR) • R²=0.9890`) executed with 0 exceptions.
- **Player Comparison Studio**: Testing `swap_athletes_btn` initially uncovered a `StreamlitWidgetAlreadyInstantiatedError` (`st.session_state['comp_p1_sel']` mutated after widget creation). Repaired in `src/dashboard/views/comparison_studio.py` using an `on_click=_swap_athletes` callback, and re-verified (`Will Anderson (DE • Alabama) <-> Lukas Van Ness (DE • Iowa)` swapped cleanly with 0 exceptions).

---

## 5. Remaining Issues / Notes

1. **Streamlit Deprecation Warnings**: Multiple dashboard views still use `use_container_width=True` (deprecated after `2025-12-31` in favor of `width='stretch'`). Functionality is unaffected, but a future cleanup should migrate those parameters.
2. **Comparison Studio Session-State Warning**: When `on_click=_swap_athletes` updates `comp_p1_sel`, Streamlit logs a benign warning that the selectbox also specifies a default `index=default_p1_idx`. Functionality works as expected.
3. **Single-Season Game Tracking Scope**: Raw competition data covers the 2023 regular season only (`N=156` tracked, `N=149` with $\ge 50$ verified scrimmage snaps), which remains an inherent dataset boundary.
