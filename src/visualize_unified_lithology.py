"""Generate the unified lithology visualization across the four merged modules.

Run from the repository root:
    python src/visualize_unified_lithology.py

Dependencies: numpy, pandas, matplotlib, openpyxl (no lasio/plotly required).

The four tracks represent:
  1. 01_well_log_lithology_classification  -> Poseidon-2 (labelled lithology)
  2. 02_w1_well_log_visualization          -> W1 (GR-derived lithology)
  3. 03_geores_reservoir_lithology         -> 15_9-17 (Geolink + Vp cutoffs)
  4. 04_adwl_reservoir                     -> ADWL-1 (Geolink + reservoir zone)
"""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
FIG_DIR = ROOT / "assets" / "figures"
MODULES = ROOT / "modules"

# Cutoffs taken from the original notebooks (geores/lithology_classification_githubdata.ipynb)
GR_CUT = 75.0          # API: above -> Shale
P_WAVE_CUT = 2500.0    # m/s: below -> Coal
CARBONATE_CUT = 4000.0 # m/s: above -> Carbonate

# Palette consistent with the original notebooks / Litho_Nomenclature_Kingdom.xlsx
LITHO_COLORS = {
    "Sandstone": "#FFD700",
    "Sand": "#F4D03F",
    "Silty Sand": "#FFF3B0",
    "Shaly Sandstone": "#D2B48C",
    "Siltstone": "#fea993",
    "Silt": "#fea993",
    "Volcanic": "#00FFFF",
    "Ferruginous Volcanic": "#4169E1",
    "Argillaceous Volcanic": "#FFA500",
    "Shale": "#054907",
    "Carbonate": "#6A5ACD",
    "Shaly Carbonate": "#4682B4",
    "Coal": "#222222",
}

GEOLINK_NAMES = {1: "Sand", 2: "Silty Sand"}


def read_table(path: Path) -> pd.DataFrame:
    if path.suffix.lower() == ".csv":
        return pd.read_csv(path)
    return pd.read_excel(path)


def load_well_01() -> tuple[pd.DataFrame, str, str]:
    """Classification module: labelled Poseidon-2 well."""
    df = read_table(MODULES / "01_well_log_lithology_classification" / "welllog_trial_dataset.xlsx")
    df = df.rename(columns={"LITOLOGI": "Lithology"}).sort_values("DEPTH")
    return df, "01 · Lithology Classification", "Poseidon-2 (labelled)"


def load_well_02() -> tuple[pd.DataFrame, str, str]:
    """W1 visualization module: corrected curves, GR-based lithology."""
    df = read_table(MODULES / "02_w1_well_log_visualization" / "w1_well_logs_corrected.xlsx")
    df = df.rename(columns={
        "GAMMA RAY": "GR",
        "LOG RESISTIVITY": "RES",
        "LOG DENSITY": "RHOB",
        "LOG NEUTRON": "NPHI",
        "LOG SONIC": "DTC",
    }).sort_values("DEPTH")
    # W1 density is given in kg/m3 in the corrected workbook
    if df["RHOB"].median() > 100:
        df["RHOB"] = df["RHOB"] / 1000.0
    df["Lithology"] = np.where(df["GR"] > GR_CUT, "Shale", "Sand")
    return df, "02 · W1 Well Log Visualization", "W1 (GR cutoff)"


def load_well_03() -> tuple[pd.DataFrame, str, str]:
    """Geores reservoir lithology module: 15_9-17 unified carbonate dataset."""
    df = read_table(MODULES / "03_geores_reservoir_lithology" / "cleaned_githubdata_unified_carbonate.xlsx")
    df = df.sort_values("DEPTH")
    gr = df["GR:1"] if "GR:1" in df.columns else df["GR"]
    base = df["LITHOLOGY_GEOLINK"].map(GEOLINK_NAMES).fillna("Sand")
    shale = gr > GR_CUT
    carbonate = df["Vp"] >= CARBONATE_CUT
    lith = np.where(carbonate & ~shale, "Carbonate",
           np.where(carbonate & shale, "Shaly Carbonate",
           np.where(shale, "Shale", base)))
    lith = np.where(df["Vp"] < P_WAVE_CUT, "Coal", lith)
    df["Lithology"] = lith
    return df, "03 · Geores Reservoir Lithology", "15_9-17 (GeoLink + Vp)"


def load_well_04() -> tuple[pd.DataFrame, str, str]:
    """ADWL reservoir module: ADWL-1 reservoir interval."""
    df = read_table(MODULES / "04_adwl_reservoir" / "DATA WELL RESERVOIR.xlsx")
    df = df.sort_values("DEPTH")
    gr = df["GR:1"] if "GR:1" in df.columns else df["GR"]
    base = df["LITHOLOGY_GEOLINK"].map(GEOLINK_NAMES).fillna("Sand")
    shale = gr > GR_CUT
    carbonate = df["Vp"] >= CARBONATE_CUT
    lith = np.where(carbonate & ~shale, "Carbonate",
           np.where(carbonate & shale, "Shaly Carbonate",
           np.where(shale, "Shale", base)))
    df["Lithology"] = lith
    return df, "04 · ADWL Reservoir", "ADWL-1 (GeoLink + Vp)"


def draw_lithology_track(ax, depth: np.ndarray, lith: np.ndarray) -> None:
    """Draw a discrete lithology column using horizontal coloured segments."""
    d = np.asarray(depth, dtype=float)
    labels = np.asarray(lith, dtype=str)
    step = np.median(np.diff(d)) if len(d) > 1 else 1.0
    for i in range(len(d)):
        bottom = d[i] - step / 2
        top = d[i] + step / 2
        ax.barh(y=(bottom + top) / 2, width=1, height=step,
                color=LITHO_COLORS.get(labels[i], "#999999"),
                edgecolor="none", align="center")


def build_overview(datasets: list[tuple[pd.DataFrame, str, str]]) -> Path:
    fig = plt.figure(figsize=(19, 11))
    fig.patch.set_facecolor("#f8fafc")
    outer = fig.add_gridspec(1, 4, left=0.05, right=0.985, top=0.88, bottom=0.14, wspace=0.28)

    for idx, (df, title, subtitle) in enumerate(datasets):
        inner = outer[idx].subgridspec(1, 3, width_ratios=[2.0, 1.6, 0.55], wspace=0.10)
        ax_gr = fig.add_subplot(inner[0])
        ax_rhob = fig.add_subplot(inner[1], sharey=ax_gr)
        ax_lith = fig.add_subplot(inner[2], sharey=ax_gr)

        depth = df["DEPTH"].to_numpy(dtype=float)
        gr_col = "GR" if "GR" in df.columns else "GR:1"
        gr = df[gr_col].to_numpy(dtype=float)
        rob = df["RHOB"].to_numpy(dtype=float)

        ax_gr.set_title(f"{title}\n{subtitle}", fontsize=10, fontweight="bold", pad=10)
        ax_gr.invert_yaxis()
        if idx == 0:
            ax_gr.set_ylabel("Depth (m)", fontsize=9)
        ax_gr.tick_params(axis="y", labelsize=8, labelleft=(idx == 0))
        ax_rhob.tick_params(axis="y", labelleft=False)
        ax_lith.tick_params(axis="y", labelleft=False)

        # Track 1: Gamma Ray
        gr_min, gr_max = np.nanpercentile(gr, [1, 99])
        gr_min, gr_max = min(0.0, gr_min), max(150.0, gr_max)
        ax_gr.plot(gr, depth, color="#1e8449", linewidth=1.0)
        ax_gr.axvline(GR_CUT, color="#1e8449", linestyle="--", linewidth=0.8, alpha=0.7)
        ax_gr.set_xlim(gr_min - 0.1 * (gr_max - gr_min), gr_max + 0.1 * (gr_max - gr_min))
        ax_gr.set_xlabel("GR (API)", color="#1e8449", fontsize=8)
        ax_gr.tick_params(axis="x", labelcolor="#1e8449", labelsize=8)
        ax_gr.grid(True, alpha=0.25, linewidth=0.5)
        ax_gr.spines["top"].set_color("#1e8449")
        ax_gr.spines["bottom"].set_color("#1e8449")

        # Track 2: Bulk density
        ax_rhob.plot(rob, depth, color="#b03a2e", linewidth=1.0)
        r_min, r_max = np.nanpercentile(rob, [1, 99])
        pad = max(0.05, 0.1 * (r_max - r_min))
        ax_rhob.set_xlim(r_min - pad, r_max + pad)
        ax_rhob.set_xlabel("RHOB (g/cc)", color="#b03a2e", fontsize=8)
        ax_rhob.tick_params(axis="x", labelcolor="#b03a2e", labelsize=8)
        ax_rhob.grid(True, alpha=0.25, linewidth=0.5)
        ax_rhob.spines["top"].set_color("#b03a2e")
        ax_rhob.spines["bottom"].set_color("#b03a2e")

        # Track 3: Lithology column
        ax_lith.set_xlim(0, 1)
        ax_lith.set_xticks([])
        ax_lith.set_xlabel("Lithology", fontsize=8)
        ax_lith.spines["top"].set_visible(False)
        ax_lith.spines["right"].set_visible(False)
        ax_lith.spines["left"].set_visible(False)
        draw_lithology_track(ax_lith, depth, df["Lithology"])

    handles = [mpatches.Patch(color=c, label=k) for k, c in LITHO_COLORS.items()]
    fig.legend(handles=handles, loc="lower center", ncol=6, fontsize=8.5,
               frameon=True, facecolor="white", edgecolor="#cbd5e1",
               title="Unified lithology legend (GR cutoff = 75 API; Vp < 2500 = Coal; Vp ≥ 4000 = Carbonate)",
               title_fontsize=8.5, bbox_to_anchor=(0.5, 0.005))
    fig.suptitle("Integrated Well Log & Reservoir Lithology — Unified View of 4 Merged Modules",
                 fontsize=15, fontweight="bold", y=0.98)
    fig.text(0.5, 0.945,
             "01 well-log-lithology-classification  ·  02 w1-well-log-visualization  ·  "
             "03 geores-reservoir-lithology  ·  04 adwl-reservoir",
             ha="center", fontsize=9, color="#475569")
    out = FIG_DIR / "unified_lithology_overview.png"
    fig.savefig(out, dpi=170, facecolor=fig.get_facecolor())
    plt.close(fig)
    return out


def build_statistics(datasets: list[tuple[pd.DataFrame, str, str]]) -> Path:
    module_colors = {"01": "#f59e0b", "02": "#8b5cf6", "03": "#3b82f6", "04": "#eab308"}
    keys = [title.split("·")[0].strip() for _, title, _ in datasets]
    counts = pd.concat([df["Lithology"].value_counts().rename(k)
                        for (df, _, _), k in zip(datasets, keys)], axis=1).fillna(0).astype(int)
    counts = counts.reindex(sorted(counts.index))

    fig, ax = plt.subplots(figsize=(11, 5.2))
    fig.patch.set_facecolor("#f8fafc")
    x = np.arange(len(counts.index))
    width = 0.78 / len(keys)
    for i, key in enumerate(keys):
        ax.bar(x + (i - (len(keys) - 1) / 2) * width, counts[key], width,
               color=module_colors[key], edgecolor="#334155", linewidth=0.4, label=key)
    ax.set_xticks(x)
    ax.set_xticklabels(counts.index, rotation=20, ha="right")
    ax.set_title("Lithology Distribution Across All Four Merged Modules", fontsize=13, fontweight="bold")
    ax.set_ylabel("Number of depth samples")
    ax.set_xlabel("Lithology class")
    ax.grid(axis="y", alpha=0.3, linewidth=0.5)
    ax.legend(title="Module", fontsize=8.5)
    plt.tight_layout()

    out = FIG_DIR / "unified_lithology_statistics.png"
    fig.savefig(out, dpi=170, facecolor=fig.get_facecolor())
    plt.close(fig)
    return out


def main() -> None:
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    datasets = [load_well_01(), load_well_02(), load_well_03(), load_well_04()]
    for out in (build_overview(datasets), build_statistics(datasets)):
        print(f"Generated: {out.relative_to(ROOT)}")
    print("\nSamples per module:")
    for df, title, _ in datasets:
        dist = ", ".join(f"{k}={v}" for k, v in df["Lithology"].value_counts().items())
        print(f"  {title}: {len(df)} rows | {dist}")


if __name__ == "__main__":
    main()
