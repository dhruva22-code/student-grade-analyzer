"""
Student Grade Analyzer
======================
Author: Dhruva Raj Singh
Description: Analyzes student grades from a CSV file and generates
             statistics, visualizations, and a performance report.
"""

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np
import os
import sys
from datetime import datetime

# ── CONFIG ──────────────────────────────────────────────────────────────────
GRADE_SCALE = {
    'A+': (95, 100),
    'A':  (90, 94),
    'B+': (80, 89),
    'B':  (70, 79),
    'C':  (60, 69),
    'D':  (50, 59),
    'F':  (0,  49),
}

COLORS = {
    'A+': '#2ecc71', 'A': '#27ae60',
    'B+': '#3498db', 'B': '#2980b9',
    'C':  '#f39c12', 'D': '#e67e22',
    'F':  '#e74c3c',
}

# ── HELPER FUNCTIONS ─────────────────────────────────────────────────────────

def assign_grade(score):
    """Assign a letter grade based on score."""
    for grade, (low, high) in GRADE_SCALE.items():
        if low <= score <= high:
            return grade
    return 'F'


def assign_grade_color(grade):
    return COLORS.get(grade, '#95a5a6')


def load_data(filepath):
    """Load and validate the CSV file."""
    try:
        df = pd.read_csv(filepath)
    except FileNotFoundError:
        print(f"❌ File not found: {filepath}")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Error reading file: {e}")
        sys.exit(1)

    # Normalize column names
    df.columns = [c.strip().lower().replace(' ', '_') for c in df.columns]

    required = {'name', 'score'}
    if not required.issubset(df.columns):
        print(f"❌ CSV must contain columns: {required}. Found: {set(df.columns)}")
        sys.exit(1)

    df['score'] = pd.to_numeric(df['score'], errors='coerce')
    df.dropna(subset=['score'], inplace=True)
    df['score'] = df['score'].clip(0, 100)
    df['grade'] = df['score'].apply(assign_grade)
    df['color'] = df['grade'].apply(assign_grade_color)

    # Optional subject column
    if 'subject' not in df.columns:
        df['subject'] = 'General'

    return df


def compute_stats(df):
    """Compute summary statistics."""
    stats = {
        'total_students': len(df),
        'mean':   round(df['score'].mean(), 2),
        'median': round(df['score'].median(), 2),
        'std':    round(df['score'].std(), 2),
        'highest': df['score'].max(),
        'lowest':  df['score'].min(),
        'pass_rate': round((df['score'] >= 50).mean() * 100, 1),
        'top_student': df.loc[df['score'].idxmax(), 'name'],
        'grade_dist': df['grade'].value_counts().to_dict(),
    }
    return stats


def print_report(df, stats):
    """Print a formatted text report to the console."""
    line = "─" * 52
    print(f"\n{'='*52}")
    print(f"  📊  STUDENT GRADE ANALYZER REPORT")
    print(f"  Generated: {datetime.now().strftime('%d %b %Y, %H:%M')}")
    print(f"{'='*52}")

    print(f"\n{line}")
    print(f"  CLASS SUMMARY")
    print(line)
    print(f"  Total Students : {stats['total_students']}")
    print(f"  Mean Score     : {stats['mean']}")
    print(f"  Median Score   : {stats['median']}")
    print(f"  Std Deviation  : {stats['std']}")
    print(f"  Highest Score  : {stats['highest']}  ({stats['top_student']})")
    print(f"  Lowest Score   : {stats['lowest']}")
    print(f"  Pass Rate      : {stats['pass_rate']}%")

    print(f"\n{line}")
    print(f"  GRADE DISTRIBUTION")
    print(line)
    for grade in ['A+', 'A', 'B+', 'B', 'C', 'D', 'F']:
        count = stats['grade_dist'].get(grade, 0)
        bar = '█' * count
        print(f"  {grade:3s}  {bar:<30} {count}")

    print(f"\n{line}")
    print(f"  STUDENT SCORES (sorted by score)")
    print(line)
    sorted_df = df.sort_values('score', ascending=False).reset_index(drop=True)
    for i, row in sorted_df.iterrows():
        medal = "🥇" if i == 0 else "🥈" if i == 1 else "🥉" if i == 2 else "  "
        print(f"  {medal} {row['name']:<20} {row['score']:>5.1f}   [{row['grade']}]")

    print(f"\n{'='*52}\n")


def plot_dashboard(df, stats, output_path="grade_report.png"):
    """Generate a 2x2 dashboard of charts and save as PNG."""
    fig = plt.figure(figsize=(14, 10), facecolor='#0f1117')
    fig.suptitle('Student Grade Analyzer — Performance Dashboard',
                 fontsize=16, fontweight='bold', color='white', y=0.98)

    ax_colors = {'bg': '#1a1d2e', 'text': '#e0e0e0', 'accent': '#3498db',
                 'grid': '#2a2d3e', 'pass': '#2ecc71', 'fail': '#e74c3c'}

    # ── 1. Bar chart: individual scores ───────────────────────────────────
    ax1 = fig.add_subplot(2, 2, 1)
    ax1.set_facecolor(ax_colors['bg'])
    sorted_df = df.sort_values('score', ascending=False)
    bars = ax1.bar(range(len(sorted_df)), sorted_df['score'],
                   color=sorted_df['color'], edgecolor='none', width=0.7)
    ax1.axhline(50, color=ax_colors['fail'], linestyle='--', linewidth=1, alpha=0.7, label='Pass mark (50)')
    ax1.axhline(stats['mean'], color='#f39c12', linestyle='--', linewidth=1, alpha=0.7, label=f"Mean ({stats['mean']})")
    ax1.set_xticks(range(len(sorted_df)))
    ax1.set_xticklabels(sorted_df['name'], rotation=45, ha='right', fontsize=7, color=ax_colors['text'])
    ax1.set_yticks(range(0, 101, 10))
    ax1.set_yticklabels(range(0, 101, 10), color=ax_colors['text'], fontsize=8)
    ax1.set_title('Individual Scores', color='white', fontsize=11, pad=10)
    ax1.set_ylabel('Score', color=ax_colors['text'], fontsize=9)
    ax1.tick_params(colors=ax_colors['text'])
    ax1.spines[:].set_color(ax_colors['grid'])
    ax1.yaxis.grid(True, color=ax_colors['grid'], linewidth=0.5)
    ax1.set_axisbelow(True)
    ax1.legend(fontsize=7, facecolor=ax_colors['bg'], labelcolor=ax_colors['text'])

    # ── 2. Pie chart: grade distribution ──────────────────────────────────
    ax2 = fig.add_subplot(2, 2, 2)
    ax2.set_facecolor(ax_colors['bg'])
    grade_counts = {g: stats['grade_dist'].get(g, 0) for g in GRADE_SCALE if stats['grade_dist'].get(g, 0) > 0}
    labels = list(grade_counts.keys())
    sizes  = list(grade_counts.values())
    colors = [COLORS[g] for g in labels]
    wedges, texts, autotexts = ax2.pie(
        sizes, labels=labels, colors=colors, autopct='%1.1f%%',
        startangle=140, pctdistance=0.8,
        wedgeprops=dict(edgecolor='#0f1117', linewidth=1.5)
    )
    for t in texts:   t.set_color('white'); t.set_fontsize(9)
    for a in autotexts: a.set_color('white'); a.set_fontsize(8)
    ax2.set_title('Grade Distribution', color='white', fontsize=11, pad=10)

    # ── 3. Histogram: score frequency ─────────────────────────────────────
    ax3 = fig.add_subplot(2, 2, 3)
    ax3.set_facecolor(ax_colors['bg'])
    n, bins, patches = ax3.hist(df['score'], bins=10, range=(0, 100),
                                 edgecolor='#0f1117', linewidth=0.8)
    for patch, left in zip(patches, bins):
        grade = assign_grade(left + 0.1)
        patch.set_facecolor(COLORS.get(grade, '#95a5a6'))
    ax3.set_title('Score Frequency Distribution', color='white', fontsize=11, pad=10)
    ax3.set_xlabel('Score Range', color=ax_colors['text'], fontsize=9)
    ax3.set_ylabel('Number of Students', color=ax_colors['text'], fontsize=9)
    ax3.tick_params(colors=ax_colors['text'])
    ax3.spines[:].set_color(ax_colors['grid'])
    ax3.yaxis.grid(True, color=ax_colors['grid'], linewidth=0.5)
    ax3.set_axisbelow(True)

    # ── 4. Stats summary card ─────────────────────────────────────────────
    ax4 = fig.add_subplot(2, 2, 4)
    ax4.set_facecolor(ax_colors['bg'])
    ax4.axis('off')

    summary_lines = [
        ("Total Students",  str(stats['total_students'])),
        ("Mean Score",       str(stats['mean'])),
        ("Median Score",     str(stats['median'])),
        ("Std Deviation",    str(stats['std'])),
        ("Highest Score",    f"{stats['highest']}  ({stats['top_student']})"),
        ("Lowest Score",     str(stats['lowest'])),
        ("Pass Rate",        f"{stats['pass_rate']}%"),
    ]

    ax4.set_title('Class Statistics', color='white', fontsize=11, pad=10)
    y = 0.88
    for label, value in summary_lines:
        ax4.text(0.05, y, label, transform=ax4.transAxes,
                 fontsize=10, color='#95a5a6', va='top')
        ax4.text(0.95, y, value, transform=ax4.transAxes,
                 fontsize=10, color='white', va='top', ha='right', fontweight='bold')
        y -= 0.12
        ax4.plot([0.05, 0.95], [y + 0.04, y + 0.04], color=ax_colors['grid'],
                 linewidth=0.5, transform=ax4.transAxes, clip_on=False)

    # Pass/fail indicator
    pass_color = '#2ecc71' if stats['pass_rate'] >= 70 else '#e74c3c'
    verdict = "✓ GOOD PERFORMANCE" if stats['pass_rate'] >= 70 else "⚠ NEEDS ATTENTION"
    ax4.text(0.5, 0.06, verdict, transform=ax4.transAxes, fontsize=11,
             color=pass_color, va='bottom', ha='center', fontweight='bold',
             bbox=dict(boxstyle='round,pad=0.4', facecolor=pass_color+'22', edgecolor=pass_color))

    plt.tight_layout(rect=[0, 0, 1, 0.96])
    plt.savefig(output_path, dpi=150, bbox_inches='tight', facecolor='#0f1117')
    plt.close()
    print(f"✅ Dashboard saved → {output_path}")


# ── MAIN ─────────────────────────────────────────────────────────────────────

def main():
    filepath = sys.argv[1] if len(sys.argv) > 1 else "students.csv"
    output   = sys.argv[2] if len(sys.argv) > 2 else "grade_report.png"

    print(f"\n🔍 Loading data from: {filepath}")
    df    = load_data(filepath)
    stats = compute_stats(df)

    print_report(df, stats)
    plot_dashboard(df, stats, output_path=output)


if __name__ == "__main__":
    main()
