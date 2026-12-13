"""
ATHLETIX AI — Dashboard View 1: Research Overview
Design 2: Next-Gen Motion Intelligence Visual Direction
- Deep navy and graphite backgrounds (#080C14, #0F172A, #131D31)
- Electric blue (#38BDF8), cyan (#22D3EE), and violet (#8B5CF6) accents
- Premium sports-tech typography and NFL athlete motion imagery
- High-quality 6-grid KPI cards with verified project metrics
- Research performance spline charts & Model architecture comparison
- Signature Athletic Alpha residual translation visualization
- Next-Gen Biomechanical Lab & Player Comparison Studio feature cards
"""

import streamlit as st
import pandas as pd
from src.dashboard.data_loader import (
    load_master_df,
    load_game_tracking_df,
    load_nested_cv_metrics,
    load_player_play_df,
    load_kinematics_df,
    load_athletic_alpha,
    load_dataset_inventory,
)
from src.dashboard.components import (
    render_editorial_header,
    render_scientific_banner,
    render_model_architecture_card,
    render_key_findings_card,
)
from src.dashboard.charts import (
    plot_cohort_performance_trend,
    plot_athletic_alpha_overview,
)


def render_page():
    # Load verified datasets
    master_df = load_master_df()
    game_df = load_game_tracking_df()
    kinematics_df = load_kinematics_df()
    play_df = load_player_play_df()
    nested_df = load_nested_cv_metrics()
    alpha_df = load_athletic_alpha()
    
    # Calculate verified statistics from genuine datasets
    total_combine_prospects = len(master_df)                                       # 510
    tracking_matched = len(game_df)                                                # 156
    primary_cohort = len(master_df[master_df["is_eligible_50_snaps"] == True])     # 149
    route_subcohort = play_df[play_df["separation_at_pass_forward"].notna()]["nfl_id"].nunique() # 51
    total_drill_trials = len(kinematics_df)                                        # 6,310
    regular_season_frames = "3.66M"                                                # 3.66M
    
    # =========================================================================
    # 1. HERO BANNER: NEXT-GEN MOTION INTELLIGENCE
    # =========================================================================
    st.markdown(
        """
        <div style="margin-bottom: 2.2rem; position: relative; background: radial-gradient(circle at 65% 25%, rgba(34, 211, 238, 0.12) 0%, rgba(56, 189, 248, 0.05) 45%, transparent 70%); border: 1px solid #1E293B; border-radius: 20px; padding: 2.0rem 2.2rem; box-shadow: 0 10px 30px rgba(0,0,0,0.5);">
            <div style="display: flex; justify-content: space-between; align-items: flex-start; flex-wrap: wrap; gap: 24px;">
                <div style="max-width: 760px;">
                    <div style="font-size: 0.82rem; font-weight: 800; color: #22D3EE; text-transform: uppercase; letter-spacing: 0.14em; margin-bottom: 10px;">
                        NEXT-GEN MOTION INTELLIGENCE //
                    </div>
                    <h1 style="font-size: 3.1rem; font-weight: 900; letter-spacing: -0.04em; line-height: 1.08; margin: 0 0 16px 0;">
                        <span style="font-style: italic; color: #FFFFFF;">DECODING MOVEMENT.</span><br>
                        <span style="font-style: italic; background: linear-gradient(135deg, #22D3EE 0%, #38BDF8 50%, #8B5CF6 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent; filter: drop-shadow(0 0 25px rgba(56, 189, 248, 0.35));">PREDICTING NFL IMPACT.</span>
                    </h1>
                    <p style="font-size: 1.05rem; color: #94A3B8; margin-top: 0; margin-bottom: 24px; line-height: 1.6; max-width: 630px;">
                        A research-driven sports intelligence platform that combines 10 Hz RFID biomechanics, motion science, and machine learning to evaluate NFL athletic performance.
                    </p>
                </div>
                <div>
                    <div class="movement-intel-card" style="background: #0F172A; border-color: #1E293B;">
                        <div class="movement-intel-title" style="color: #FFFFFF; display: flex; justify-content: space-between; align-items: center;">
                            <span>Motion Intelligence</span>
                            <span style="font-size: 0.68rem; font-weight: 800; color: #22D3EE; background: rgba(34, 211, 238, 0.14); padding: 2px 8px; border-radius: 9999px;">10 HZ LIVE</span>
                        </div>
                        <div class="movement-intel-item" style="background: #080C14; border-color: #1E293B;">
                            <div class="movement-intel-icon" style="background: rgba(34, 211, 238, 0.15); color: #22D3EE;">🏃</div>
                            <div class="movement-intel-text">Sprint Mechanics</div>
                        </div>
                        <div class="movement-intel-item" style="background: #080C14; border-color: #1E293B;">
                            <div class="movement-intel-icon" style="background: rgba(56, 189, 248, 0.15); color: #38BDF8;">⚙️</div>
                            <div class="movement-intel-text">Change of Direction</div>
                        </div>
                        <div class="movement-intel-item" style="background: #080C14; border-color: #1E293B;">
                            <div class="movement-intel-icon" style="background: rgba(139, 92, 246, 0.15); color: #8B5CF6;">⚡</div>
                            <div class="movement-intel-text">Acceleration / Deceleration</div>
                        </div>
                        <div class="movement-intel-item" style="background: #080C14; border-color: #1E293B;">
                            <div class="movement-intel-icon" style="background: rgba(34, 211, 238, 0.15); color: #22D3EE;">🎯</div>
                            <div class="movement-intel-text">Movement Efficiency</div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    def _nav_to_page(page_name: str):
        st.session_state["nav_selection"] = page_name

    # Hero Navigation Action Buttons (Functional Streamlit Routing via on_click)
    hero_btn_col1, hero_btn_col2, _ = st.columns([1.3, 1.3, 3])
    with hero_btn_col1:
        st.button(
            "Explore Prospects ➔",
            key="hero_explore_btn",
            width="stretch",
            on_click=_nav_to_page,
            args=("Prospect Explorer",),
        )
    with hero_btn_col2:
        st.button(
            "Biomechanical Lab ⚡",
            key="hero_bio_btn",
            width="stretch",
            on_click=_nav_to_page,
            args=("Biomechanical Lab",),
        )

    st.markdown("<div style='height: 12px;'></div>", unsafe_allow_html=True)

    # =========================================================================
    # 2. 6-GRID INTERACTIVE KPI METRICS ROW (Design 2: Cyan & Electric Blue)
    # =========================================================================
    def _nav_prospects(cohort_value: str):
        for k in ["prospect_search", "prospect_pos", "prospect_draft"]:
            if k in st.session_state:
                del st.session_state[k]
        st.session_state["prospect_cohort"] = cohort_value
        st.session_state["nav_selection"] = "Prospect Explorer"

    def _nav_drills():
        st.session_state["bio_focus_drills"] = True
        st.session_state["nav_selection"] = "Biomechanical Lab"

    def _open_drilldown(panel_name: str):
        if st.session_state.get("overview_drilldown") == panel_name:
            st.session_state["overview_drilldown"] = None
        else:
            st.session_state["overview_drilldown"] = panel_name

    kpi_specs = [
        {
            "key": "kpi_card_prospects",
            "btn_label": "View All 510 ↗",
            "icon": "👥",
            "icon_style": "background: #131D31; color: #38BDF8;",
            "num": f"{total_combine_prospects}",
            "label": "Combine Prospects",
            "active": False,
            "help": "Open Prospect Explorer with all 510 Combine prospects",
            "on_click": _nav_prospects,
            "args": ("All Prospects (510)",),
        },
        {
            "key": "kpi_card_tracked",
            "btn_label": "View 156 ↗",
            "icon": "🏃",
            "icon_style": "",
            "num": f"{tracking_matched}",
            "label": "In-Game Tracked",
            "active": True,
            "help": "Open Prospect Explorer filtered to 156 players with 2023 game tracking",
            "on_click": _nav_prospects,
            "args": ("Tracked in 2023 Games (156)",),
        },
        {
            "key": "kpi_card_cohort",
            "btn_label": "View 149 ↗",
            "icon": "📚",
            "icon_style": "background: #131D31; color: #8B5CF6;",
            "num": f"{primary_cohort}",
            "label": "Research Cohort",
            "active": False,
            "help": "Open Prospect Explorer filtered to 149 eligible players (≥50 scrimmage snaps)",
            "on_click": _nav_prospects,
            "args": ("Primary Cohort (≥50 Snaps, 149)",),
        },
        {
            "key": "kpi_card_route_sep",
            "btn_label": "Inspect 51 ↗",
            "icon": "🔬",
            "icon_style": "background: #131D31; color: #22D3EE;",
            "num": f"{route_subcohort}",
            "label": "Route Separation",
            "active": False,
            "help": "Inspect the 51-player route separation subcohort and definitions",
            "on_click": _open_drilldown,
            "args": ("route_separation",),
        },
        {
            "key": "kpi_card_drills",
            "btn_label": "Explore 6,310 ↗",
            "icon": "🏋️",
            "icon_style": "background: #131D31; color: #38BDF8;",
            "num": f"{total_drill_trials:,}",
            "label": "Drill Trials",
            "active": False,
            "help": "Open Biomechanical Lab drill-trial explorer (6,310 Combine trials)",
            "on_click": _nav_drills,
            "args": (),
        },
        {
            "key": "kpi_card_frames",
            "btn_label": "Coverage 3.66M ↗",
            "icon": "💾",
            "icon_style": "background: #131D31; color: #8B5CF6;",
            "num": f"{regular_season_frames}",
            "label": "Tracking Frames",
            "active": False,
            "help": "Inspect 2023 NFL tracking frame coverage and player-level metrics",
            "on_click": _open_drilldown,
            "args": ("tracking_frames",),
        },
    ]

    kpi_cols = st.columns(6)
    for col, spec in zip(kpi_cols, kpi_specs):
        with col:
            if spec["active"]:
                card_cls = "kpi-dark-card kpi-dark-card-active"
                card_style = "background: linear-gradient(135deg, rgba(6, 182, 212, 0.18) 0%, rgba(15, 23, 42, 0.95) 100%); border: 1.5px solid #22D3EE; box-shadow: 0 0 22px rgba(34, 211, 238, 0.28); margin-bottom: 8px;"
                icon_cls = "kpi-dark-icon-wrap kpi-dark-icon-wrap-cyan"
                num_style = "color: #22D3EE;"
                lbl_style = "color: #FFFFFF; font-weight: 700;"
            else:
                card_cls = "kpi-dark-card"
                card_style = "background: #0F172A; border-color: #1E293B; margin-bottom: 8px;"
                icon_cls = "kpi-dark-icon-wrap"
                num_style = "color: #FFFFFF;"
                lbl_style = ""

            card_html = (
                f'<div class="{card_cls}" style="{card_style}">'
                f'<div class="{icon_cls}" style="{spec["icon_style"]}">{spec["icon"]}</div>'
                '<div>'
                f'<div class="kpi-dark-num" style="{num_style}">{spec["num"]}</div>'
                f'<div class="kpi-dark-label" style="{lbl_style}">{spec["label"]}</div>'
                '</div>'
                '</div>'
            )
            st.markdown(card_html, unsafe_allow_html=True)
            st.button(
                spec["btn_label"],
                key=spec["key"],
                help=spec["help"],
                on_click=spec["on_click"],
                args=spec["args"],
                width="stretch",
            )

    st.markdown("<div style='height: 10px;'></div>", unsafe_allow_html=True)

    # =========================================================================
    # 2B. INTERACTIVE KPI DRILLDOWN PANELS (Route Separation / Tracking Frames)
    # =========================================================================
    active_drilldown = st.session_state.get("overview_drilldown")
    if active_drilldown == "route_separation":
        dd_head1, dd_head2 = st.columns([5, 1])
        with dd_head1:
            st.markdown(
                '<div style="font-size: 0.78rem; font-weight: 800; color: #22D3EE; text-transform: uppercase; letter-spacing: 0.12em;">ROUTE SEPARATION SUBCOHORT //</div>'
                '<div style="font-size: 1.45rem; font-weight: 800; color: #FFFFFF; margin-bottom: 4px;">Route Separation Analysis (N=51 Players)</div>',
                unsafe_allow_html=True,
            )
        with dd_head2:
            if st.button("✕ Close", key="close_route_sep_dd", width="stretch"):
                st.session_state["overview_drilldown"] = None
                st.rerun()

        if play_df.empty:
            st.warning("Player play dataset (`player_play_features.parquet`) is currently unavailable.")
        else:
            sep_plays = play_df[play_df["separation_at_pass_forward"].notna()].copy()
            if sep_plays.empty:
                st.info("No route separation observations found in the loaded dataset.")
            else:
                render_scientific_banner(
                    "Route Separation Metric Definitions",
                    "• <strong>Separation at Pass Forward (yd):</strong> Euclidean distance between the targeted/route-running offensive player and the nearest defender at the instant the forward pass is thrown (<code>separation_at_pass_forward</code>).<br>"
                    "• <strong>Player Get-Off (s):</strong> Snap-reaction acceleration latency at play start (<code>player_get_off</code>).<br>"
                    "• <strong>Subcohort Scope:</strong> Computed exclusively across <strong>51 unique offensive skill prospects</strong> (WR, SLOT_WR, TE, RB, FB) over <strong>9,393 verified route plays</strong> in 2023 regular-season games.",
                )

                player_sep = (
                    sep_plays.groupby("nfl_id", as_index=False)
                    .agg(
                        route_plays=("play_id", "count"),
                        mean_separation=("separation_at_pass_forward", "mean"),
                        median_separation=("separation_at_pass_forward", "median"),
                        p90_separation=("separation_at_pass_forward", lambda s: s.quantile(0.90)),
                        mean_get_off=("player_get_off", "mean"),
                        max_route_speed=("play_max_speed", "max"),
                        primary_alignment=("lined_up_position", lambda s: s.mode().iloc[0] if not s.mode().empty else "N/A"),
                    )
                )
                if not master_df.empty:
                    player_sep = player_sep.merge(
                        master_df[["nfl_id", "display_name", "nfl_position", "college_name"]],
                        on="nfl_id",
                        how="left",
                    )

                m1, m2, m3, m4 = st.columns(4)
                m1.metric("Subcohort Players", f"{len(player_sep)}")
                m2.metric("Route Observations", f"{len(sep_plays):,}")
                m3.metric("Mean Separation", f"{sep_plays['separation_at_pass_forward'].mean():.2f} yd")
                m4.metric("Median Separation", f"{sep_plays['separation_at_pass_forward'].median():.2f} yd")

                pos_opts = ["All Alignments"] + sorted(player_sep["primary_alignment"].dropna().unique().tolist())
                sel_align = st.selectbox("Filter by Primary Route Alignment", pos_opts, key="route_sep_align_filter")
                disp_sep = player_sep.copy()
                if sel_align != "All Alignments":
                    disp_sep = disp_sep[disp_sep["primary_alignment"] == sel_align]
                disp_sep = disp_sep.sort_values("mean_separation", ascending=False)

                st.dataframe(
                    disp_sep[[
                        "display_name", "nfl_position", "primary_alignment", "college_name",
                        "route_plays", "mean_separation", "median_separation", "p90_separation",
                        "mean_get_off", "max_route_speed"
                    ]].rename(columns={
                        "display_name": "Player",
                        "nfl_position": "Pos",
                        "primary_alignment": "Alignment",
                        "college_name": "College",
                        "route_plays": "Route Plays",
                        "mean_separation": "Mean Sep (yd)",
                        "median_separation": "Median Sep (yd)",
                        "p90_separation": "P90 Sep (yd)",
                        "mean_get_off": "Mean Get-Off (s)",
                        "max_route_speed": "Max Route Speed (yd/s)",
                    }).style.format({
                        "Mean Sep (yd)": "{:.2f}",
                        "Median Sep (yd)": "{:.2f}",
                        "P90 Sep (yd)": "{:.2f}",
                        "Mean Get-Off (s)": "{:.2f}",
                        "Max Route Speed (yd/s)": "{:.2f}",
                    }),
                    width="stretch",
                    height=320,
                    hide_index=True,
                )

    elif active_drilldown == "tracking_frames":
        dd_head1, dd_head2 = st.columns([5, 1])
        with dd_head1:
            st.markdown(
                '<div style="font-size: 0.78rem; font-weight: 800; color: #8B5CF6; text-transform: uppercase; letter-spacing: 0.12em;">TELEMETRY COVERAGE OVERVIEW //</div>'
                '<div style="font-size: 1.45rem; font-weight: 800; color: #FFFFFF; margin-bottom: 4px;">2023 NFL Tracking Frame Coverage (3.66M Observations)</div>',
                unsafe_allow_html=True,
            )
        with dd_head2:
            if st.button("✕ Close", key="close_frames_dd", width="stretch"):
                st.session_state["overview_drilldown"] = None
                st.rerun()

        inv_df = load_dataset_inventory()
        raw_frames_count = 3665443
        if not inv_df.empty and "filename" in inv_df.columns:
            gt_row = inv_df[inv_df["filename"] == "game_tracking_2023.csv"]
            if not gt_row.empty:
                raw_frames_count = int(gt_row["row_count"].iloc[0])

        render_scientific_banner(
            "Frame Observations vs. Unique Players",
            f"• <strong>3.66M ({raw_frames_count:,})</strong> represents total 10 Hz frame-level tracking observations recorded in <code>data/raw/game_tracking_2023.csv</code> — <strong>NOT unique players</strong>.<br>"
            "• Across the <strong>156 Combine-matched 2023 rookies</strong> in <code>game_tracking_features_2023.parquet</code>, <strong>2,953,890</strong> active movement frames were aggregated into player-level game speed and distance metrics (149 meeting the ≥50 scrimmage snap threshold).",
        )

        if game_df.empty:
            st.warning("Game tracking summary dataset (`game_tracking_features_2023.parquet`) is currently unavailable.")
        else:
            cov_df = game_df.copy()
            if not master_df.empty:
                cov_df = cov_df.merge(
                    master_df[["nfl_id", "display_name", "nfl_position", "college_name"]],
                    on="nfl_id",
                    how="left",
                )

            t1, t2, t3, t4 = st.columns(4)
            t1.metric("Raw 2023 Tracking Frames", f"{raw_frames_count:,}")
            t2.metric("Active Prospect Frames", f"{int(cov_df['active_movement_frames'].sum()):,}")
            t3.metric("Tracked Prospects", f"{len(cov_df)} (149 ≥50 Snaps)")
            t4.metric("Median Frames / Player", f"{int(cov_df['active_movement_frames'].median()):,}")

            cov_disp = cov_df.sort_values("active_movement_frames", ascending=False)
            st.dataframe(
                cov_disp[[
                    "display_name", "nfl_position", "college_name",
                    "active_movement_frames", "verified_scrimmage_snaps", "games_with_snaps",
                    "total_distance_traveled_yds", "game_speed_p95", "is_eligible_50_snaps"
                ]].rename(columns={
                    "display_name": "Player",
                    "nfl_position": "Pos",
                    "college_name": "College",
                    "active_movement_frames": "Active Frames",
                    "verified_scrimmage_snaps": "Scrimmage Snaps",
                    "games_with_snaps": "Games",
                    "total_distance_traveled_yds": "Total Distance (yd)",
                    "game_speed_p95": "Game P95 Speed (yd/s)",
                    "is_eligible_50_snaps": "≥50 Snaps",
                }).style.format({
                    "Active Frames": "{:,}",
                    "Scrimmage Snaps": "{:,}",
                    "Total Distance (yd)": "{:,.1f}",
                    "Game P95 Speed (yd/s)": "{:.2f}",
                }),
                width="stretch",
                height=320,
                hide_index=True,
            )

    # =========================================================================
    # 3. MIDDLE ANALYTICAL ROW (Research Performance & Models)
    # =========================================================================
    col_trend, col_model, col_findings = st.columns([10, 8, 7])
    
    with col_trend:
        # Card 1: Cohort Performance Trend with Real Metric Radio Toggle
        t_head_col, t_toggle_col = st.columns([2.2, 1.2])
        with t_head_col:
            st.markdown(
                '<div style="display: flex; align-items: center; gap: 8px; margin-top: 4px;">'
                '<span style="font-size: 1.1rem; color: #38BDF8;">📈</span>'
                '<span style="font-size: 1.05rem; font-weight: 800; color: #FFFFFF; letter-spacing: -0.02em;">Cohort Performance Trend</span>'
                '</div>',
                unsafe_allow_html=True
            )
        with t_toggle_col:
            trend_metric = st.radio("Trend Metric", ["R²", "RMSE"], horizontal=True, label_visibility="collapsed", key="overview_trend_metric")
            
        st.plotly_chart(plot_cohort_performance_trend(nested_df, trend_metric), width="stretch", config={"displayModeBar": False})

    with col_model:
        # Card 2: Model Architecture Comparison Table (Design 2 Component)
        st.markdown(render_model_architecture_card(), unsafe_allow_html=True)

    with col_findings:
        # Card 3: Key Research Findings Checklist (Design 2 Component)
        st.markdown(render_key_findings_card(), unsafe_allow_html=True)

    # =========================================================================
    # 4. SIGNATURE ATHLETIC ALPHA RESIDUAL VISUALIZATION
    # =========================================================================
    st.markdown(
        """
        <div class="dark-card" style="background: #0F172A; border-color: #1E293B; margin-top: 0.5rem; margin-bottom: 1.5rem;">
            <div style="display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: 1.0rem; flex-wrap: wrap; gap: 12px;">
                <div>
                    <div style="font-size: 0.76rem; font-weight: 800; color: #8B5CF6; text-transform: uppercase; letter-spacing: 0.12em; margin-bottom: 4px;">
                        RESIDUAL TRANSLATION INTELLIGENCE //
                    </div>
                    <div style="font-size: 1.35rem; font-weight: 800; color: #FFFFFF; letter-spacing: -0.02em;">
                        Athletic Alpha: In-Game Speed vs. Combine Projections
                    </div>
                    <div style="font-size: 0.85rem; color: #94A3B8; margin-top: 2px;">
                        Quantifying out-of-fold linear residual deltas: α = y_actual - ŷ_ModelA across the N=149 primary scrimmage cohort.
                    </div>
                </div>
                <div style="display: flex; gap: 8px;">
                    <span class="pill-badge pill-badge-cyan">Cyan: Overperformed Projections</span>
                    <span class="pill-badge pill-badge-violet">Violet: Underperformed Projections</span>
                </div>
            </div>
        """,
        unsafe_allow_html=True,
    )
    
    alpha_col1, alpha_col2 = st.columns([14, 9])
    
    with alpha_col1:
        if not alpha_df.empty:
            st.plotly_chart(plot_athletic_alpha_overview(alpha_df), width="stretch", config={"displayModeBar": False})
            
    with alpha_col2:
        if not alpha_df.empty:
            mean_alpha = alpha_df["athletic_alpha_raw"].mean()
            std_alpha = alpha_df["athletic_alpha_raw"].std()
            high_out = len(alpha_df[alpha_df["athletic_alpha_zscore"] >= 1.0])
            high_under = len(alpha_df[alpha_df["athletic_alpha_zscore"] <= -1.0])
            
            st.markdown(
                f"""
                <div style="background: #080C14; border: 1px solid #1E293B; border-radius: 14px; padding: 1.2rem; height: 260px; display: flex; flex-direction: column; justify-content: space-between;">
                    <div>
                        <div style="font-size: 0.76rem; font-weight: 700; color: #22D3EE; text-transform: uppercase; letter-spacing: 0.08em; margin-bottom: 8px;">
                            Cohort Statistical Properties
                        </div>
                        <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 10px; margin-bottom: 12px;">
                            <div style="background: #0F172A; padding: 8px 12px; border-radius: 10px; border: 1px solid #1E293B;">
                                <div style="font-size: 0.72rem; color: #94A3B8;">Mean Alpha</div>
                                <div style="font-size: 1.15rem; font-weight: 800; color: #FFFFFF;">{mean_alpha:.4f} <span style="font-size: 0.7rem; color: #94A3B8;">yd/s</span></div>
                            </div>
                            <div style="background: #0F172A; padding: 8px 12px; border-radius: 10px; border: 1px solid #1E293B;">
                                <div style="font-size: 0.72rem; color: #94A3B8;">Residual Spread</div>
                                <div style="font-size: 1.15rem; font-weight: 800; color: #FFFFFF;">{std_alpha:.4f} <span style="font-size: 0.7rem; color: #94A3B8;">yd/s</span></div>
                            </div>
                        </div>
                    </div>
                    <div style="font-size: 0.80rem; color: #94A3B8; line-height: 1.5; border-top: 1px solid #1E293B; padding-top: 8px;">
                        • <strong style="color: #22D3EE;">{high_out} High Overperformers</strong> (Z ≥ +1.0) game speed exceeded Combine expectations.<br>
                        • <strong style="color: #8B5CF6;">{high_under} High Underperformers</strong> (Z ≤ -1.0) observed game speed fell below projections.<br>
                        • Residuals reflect offensive scheme, pursuit geometry, and game context.
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
    st.markdown('</div>', unsafe_allow_html=True)

    # =========================================================================
    # 5. BOTTOM ROW: 3 FEATURE NAVIGATION CARDS (Functional Navigation Routing)
    # =========================================================================
    f_col1, f_col2, f_col3 = st.columns(3)
    
    with f_col1:
        st.markdown(
            """
            <div class="feature-hero-card" style="background-image: linear-gradient(180deg, rgba(15,23,42,0.70) 0%, rgba(8,12,20,0.95) 100%), url('https://images.unsplash.com/photo-1541534741688-6078c6bfb5c5?auto=format&fit=crop&w=700&q=80'); background-size: cover; background-position: center; border-color: #1E293B;">
                <div class="feature-card-content">
                    <div class="feature-card-icon-pill" style="background: linear-gradient(135deg, #06B6D4 0%, #3B82F6 100%); color: #FFFFFF;">🏃</div>
                    <div class="feature-card-title-row">
                        <span class="feature-card-title">Biomechanical Lab</span>
                        <span class="pill-badge pill-badge-cyan" style="font-size: 0.68rem;">Hero Experience</span>
                    </div>
                    <div class="feature-card-desc">
                        Explore sprint curve modeling, COD turn preservation, and 3D motion kinematics.
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.button(
            "Launch Biomechanical Lab ➔",
            key="nav_btn_bio",
            width="stretch",
            on_click=_nav_to_page,
            args=("Biomechanical Lab",),
        )

    with f_col2:
        st.markdown(
            """
            <div class="feature-hero-card" style="background-image: linear-gradient(180deg, rgba(15,23,42,0.70) 0%, rgba(8,12,20,0.95) 100%), url('https://images.unsplash.com/photo-1566577739112-5180d4bf9390?auto=format&fit=crop&w=700&q=80'); background-size: cover; background-position: center; border-color: #1E293B;">
                <div class="feature-card-content">
                    <div class="feature-card-icon-pill" style="background: linear-gradient(135deg, #8B5CF6 0%, #3B82F6 100%); color: #FFFFFF;">⚖️</div>
                    <div class="feature-card-title-row">
                        <span class="feature-card-title">Player Comparison Studio</span>
                        <span class="pill-badge pill-badge-violet" style="font-size: 0.68rem;">Signature Feature</span>
                    </div>
                    <div class="feature-card-desc">
                        Head-to-head multi-dimensional athletic matchup evaluation across verified NFL metrics.
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.button(
            "Launch Comparison Studio ➔",
            key="nav_btn_comp",
            width="stretch",
            on_click=_nav_to_page,
            args=("Player Comparison",),
        )

    with f_col3:
        st.markdown(
            """
            <div class="feature-hero-card" style="background-image: linear-gradient(180deg, rgba(15,23,42,0.70) 0%, rgba(8,12,20,0.95) 100%), radial-gradient(circle at top right, rgba(56,189,248,0.2) 0%, transparent 60%); border-color: #1E293B;">
                <div class="feature-card-content">
                    <div class="feature-card-icon-pill" style="background: linear-gradient(135deg, #38BDF8 0%, #06B6D4 100%); color: #FFFFFF;">📚</div>
                    <div class="feature-card-title-row">
                        <span class="feature-card-title">Predictive Model Lab</span>
                        <span class="pill-badge pill-badge-blue" style="font-size: 0.68rem;">Machine Learning</span>
                    </div>
                    <div class="feature-card-desc">
                        Nested cross-validation benchmarks and bootstrap uncertainty quantification.
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.button(
            "Launch Model Performance ➔",
            key="nav_btn_model",
            width="stretch",
            on_click=_nav_to_page,
            args=("Model Performance",),
        )

    # Scientific Caution & Integrity Banner
    st.markdown("<div style='height: 10px;'></div>", unsafe_allow_html=True)
    render_scientific_banner(
        "Scientific Boundary Notice",
        "Empirical nested cross-validation demonstrates that the Traditional Combine baseline (Model A, R² = 0.9381) "
        "statistically outperforms the current Hybrid model (Model C, R² = 0.9311; p = 0.0069) for predicting global in-game straight-line speed. "
        "Sensor features do not replace stopwatches for straight-line speed, but provide qualitative diagnostic insight into Change-of-Direction mechanics and Athletic Alpha."
    )

