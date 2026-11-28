from __future__ import annotations

from pathlib import Path

from typer.testing import CliRunner

import tubesentry
from tubesentry.cli import app
from tubesentry.core.auditor import (
    analyze_attribution_and_breakpoints,
    compute_quality_economics,
)
from tubesentry.core.heuristics import is_gvp_or_mobile_app
from tubesentry.integrations import (
    generate_adh_quality_sql,
    generate_demand_gen_hygiene_script,
)

runner = CliRunner()


def test_qcpm_and_vendor_breakeven_math() -> None:
    # 30% waste on $9.29 nominal CPM ($929 spend / 100k impressions) -> $13.27 qCPM, ~1.36x (+35.7%) break-even
    econ = compute_quality_economics(
        total_spend=929.0,
        total_impressions=100_000,
        total_wasted_spend=278.7,
        gvp_app_spend=92.9,
        on_target_spend=464.5,
    )
    assert econ.nominal_cpm == 9.29
    assert econ.qualified_delivery_rate == 0.7
    assert econ.qualified_cpm == 13.27
    assert econ.on_target_cpm == 18.58
    assert econ.vendor_breakeven_multiplier == 1.36
    assert econ.vendor_breakeven_premium_pct == 36.0
    assert econ.gvp_mobile_app_spend == 92.9
    assert econ.gvp_mobile_app_percentage == 10.0


def test_gvp_and_mobile_app_detection(tmp_path: Path) -> None:
    assert is_gvp_or_mobile_app("mobileapp::1-com.candycrush.saga") == (True, "MOBILE_APP_PLACEMENT")
    assert is_gvp_or_mobile_app("random-blog-news.com") == (True, "GVP_THIRD_PARTY_SITE")
    assert is_gvp_or_mobile_app("anonymous.google") == (True, "GVP_ANONYMOUS_PARTNER")
    assert is_gvp_or_mobile_app("youtube.com/channel/UCBJycsmduvYEL83R_U4JriQ") == (False, "")

    csv_file = tmp_path / "gvp_mix.csv"
    csv_file.write_text(
        """Placement,Placement name,Cost,Impr.,Views,Clicks,Conversions,View-through conv.,Day
mobileapp::1-com.kids.coloring,Coloring App,300.00,30000,0,50,0,0,2026-05-15
daily-clickbait-site.net,Clickbait Blog,200.00,20000,100,10,0,0,2026-07-10
youtube.com/channel/UCBJycsmduvYEL83R_U4JriQ,MKBHD Tech,500.00,50000,15000,200,10,9,2026-09-01
""",
        encoding="utf-8",
    )

    report = tubesentry.audit_placements(report=csv_file, print_banner=False)
    assert report.quality_economics is not None
    assert report.quality_economics.gvp_mobile_app_spend == 500.0
    assert report.quality_economics.gvp_mobile_app_percentage == 50.0
    assert report.category_breakdowns["GVP_MOBILE_APP_LEAK"].channel_count == 2

    assert report.attribution_health is not None
    assert report.attribution_health.attribution_inflation_warning is True
    assert report.attribution_health.vtc_evc_share_pct == 90.0
    # Date range 2026-05-15 -> 2026-09-01 spans all 3 documented 2026 breakpoints
    assert len(report.attribution_health.platform_breakpoints_detected) == 3


def test_adh_sql_and_demand_gen_script_generators(tmp_path: Path) -> None:
    sql = generate_adh_quality_sql(lookback_days=45)
    assert "adh.google_ads_impressions" in sql
    assert "adh.google_ads_active_views" in sql
    assert "adh.google_ads_creative_conversions" in sql
    assert "UNION ALL" in sql
    assert "groupm_viewable_impressions" in sql
    assert "audible_and_fully_visible_watchtime_msec" in sql
    assert "INTERVAL 45 DAY" in sql

    script = generate_demand_gen_hygiene_script(dry_run=True)
    assert "DEMAND_GEN" in script
    assert "ALL_OWNED_AND_OPERATED_CHANNELS" in script
    assert "GENERATE_ENHANCED_YOUTUBE_VIDEOS" in script
    assert "MOBILE_APPLICATION" in script

    adh_out = tmp_path / "adh.sql"
    res1 = runner.invoke(app, ["export", "adh", "--out", str(adh_out), "--days", "14"])
    assert res1.exit_code == 0
    assert adh_out.exists()

    dg_out = tmp_path / "dg.js"
    res2 = runner.invoke(app, ["export", "demand-gen-audit", "--out", str(dg_out)])
    assert res2.exit_code == 0
    assert dg_out.exists()


def test_attribution_health_empty_df() -> None:
    import pandas as pd

    health = analyze_attribution_and_breakpoints(pd.DataFrame())
    assert health.attribution_inflation_warning is False
    assert health.platform_breakpoints_detected == []
