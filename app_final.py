import io
from datetime import datetime

import numpy as np
import pandas as pd
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go

# ------------------------------------------------------------
# PAGE CONFIGURATION
# ------------------------------------------------------------
st.set_page_config(
    page_title="Data Cleaner Agent",
    page_icon="🧹",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ------------------------------------------------------------
# PREMIUM MIDNIGHT NAVY + ELECTRIC BLUE DESIGN
# ------------------------------------------------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Space+Grotesk:wght@500;600;700&display=swap');

:root {
    --navy: #071426;
    --navy2: #0D203B;
    --blue: #3478F6;
    --cyan: #42D6FF;
    --ink: #EAF2FF;
    --muted: #9FB1CA;
}
.stApp {
    background:
      radial-gradient(circle at 8% 0%, rgba(52,120,246,.16), transparent 28%),
      radial-gradient(circle at 95% 12%, rgba(66,214,255,.09), transparent 24%),
      #071426;
    color: var(--ink);
    font-family: 'DM Sans', sans-serif;
}
[data-testid="stHeader"] { background: rgba(7,20,38,.85); }
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0D203B 0%, #08172B 100%);
    border-right: 1px solid rgba(125,166,230,.16);
}
[data-testid="stSidebar"] * { color: #EAF2FF; }
h1,h2,h3 { font-family: 'Space Grotesk', sans-serif !important; color: #F4F8FF !important; }
p, label, .stMarkdown, [data-testid="stCaptionContainer"] { color: #C4D2E5; }
.hero {
    padding: 34px 36px;
    border: 1px solid rgba(91,151,255,.28);
    border-radius: 24px;
    background: linear-gradient(120deg, rgba(17,43,78,.98), rgba(9,26,49,.94));
    box-shadow: 0 18px 55px rgba(0,0,0,.24);
    margin: 8px 0 24px 0;
}
.eyebrow {
    color: #62D8FF; letter-spacing: 2.2px; font-size: 11px;
    font-weight: 800; text-transform: uppercase;
}
.hero h1 { font-size: clamp(34px, 5vw, 54px); margin: 8px 0 8px 0; }
.hero p { color: #B9CBE2; font-size: 16px; max-width: 760px; }
.hero-pill {
    display:inline-block; padding:7px 12px; margin: 6px 6px 0 0;
    border:1px solid rgba(98,216,255,.3); border-radius:99px;
    color:#BFEFFF; background:rgba(52,120,246,.12); font-size:12px;
}
.section-label {
    color:#67D8FF; font-size:11px; font-weight:800;
    letter-spacing:1.8px; text-transform:uppercase; margin-bottom:4px;
}
.metric-card {
    background: linear-gradient(145deg, rgba(18,43,76,.98), rgba(10,27,49,.98));
    border:1px solid rgba(111,161,235,.20); border-radius:17px;
    padding:17px 19px; min-height:112px;
}
.metric-label { color:#9FB5D2; font-size:12px; font-weight:700; letter-spacing:.5px; }
.metric-value { color:#F4F8FF; font-size:29px; font-weight:800; margin-top:5px; }
.metric-note { color:#6DDCFF; font-size:11px; margin-top:2px; }
.info-card {
    padding:18px; border-radius:16px; background:rgba(16,39,69,.78);
    border:1px solid rgba(111,161,235,.17); height:100%;
}
.info-card h4 { color:#F2F7FF; margin:0 0 7px 0; font-size:16px; }
.info-card p { color:#AFC1D8; margin:0; font-size:13px; }
div[data-testid="stMetric"] {
    background:linear-gradient(145deg, #122B4C, #0A1B31);
    border:1px solid rgba(111,161,235,.20);
    padding:15px 17px; border-radius:16px;
}
div[data-testid="stMetricLabel"] { color:#AFC1D8; }
div[data-testid="stMetricValue"] { color:#F4F8FF; }
.stButton > button, .stDownloadButton > button {
    background:linear-gradient(90deg,#2867E8,#278FEF);
    color:white; border:0; border-radius:10px; font-weight:700;
    padding: .55rem 1rem;
}
.stButton > button:hover, .stDownloadButton > button:hover {
    border:1px solid #68D8FF; color:white; background:#1B58C8;
}
.stTabs [data-baseweb="tab-list"] {
    gap:6px; background:rgba(11,29,52,.8); padding:7px;
    border:1px solid rgba(111,161,235,.16); border-radius:13px;
}
.stTabs [data-baseweb="tab"] {
    color:#AFC1D8; border-radius:9px; padding:9px 13px;
}
.stTabs [aria-selected="true"] { background:#1B4FA3 !important; color:white !important; }
[data-testid="stDataFrame"] { border:1px solid rgba(111,161,235,.18); border-radius:12px; }
.stAlert { border-radius:12px; }
hr { border-color:rgba(111,161,235,.18); }
.small-muted { color:#91A8C6; font-size:12px; }
</style>
""", unsafe_allow_html=True)

# ------------------------------------------------------------
# HELPERS
# ------------------------------------------------------------
PLOT_TEMPLATE = "plotly_dark"

def style_chart(fig, height=380):
    fig.update_layout(
        template=PLOT_TEMPLATE,
        height=height,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(10,27,49,0.35)",
        font=dict(family="DM Sans", color="#DCE9FA"),
        margin=dict(l=18, r=18, t=55, b=18),
        title_font=dict(size=17, color="#F4F8FF"),
        legend_title_text="",
    )
    fig.update_xaxes(gridcolor="rgba(145,168,198,.12)", zerolinecolor="rgba(145,168,198,.15)")
    fig.update_yaxes(gridcolor="rgba(145,168,198,.12)", zerolinecolor="rgba(145,168,198,.15)")
    return fig

def metric_card(label, value, note=""):
    st.markdown(
        f'<div class="metric-card"><div class="metric-label">{label}</div>'
        f'<div class="metric-value">{value}</div><div class="metric-note">{note}</div></div>',
        unsafe_allow_html=True,
    )

def safe_numeric_columns(df):
    cols = df.select_dtypes(include=np.number).columns.tolist()
    return [c for c in cols if not any(x in str(c).lower() for x in ["id", "code", "zip", "postal"])]

def make_excel_report(original, cleaned, missing_report, audit_df, validation_df):
    output = io.BytesIO()
    with pd.ExcelWriter(output, engine="openpyxl") as writer:
        cleaned.to_excel(writer, index=False, sheet_name="Cleaned_Data")
        original.to_excel(writer, index=False, sheet_name="Original_Data")
        missing_report.to_excel(writer, index=False, sheet_name="Missing_Values")
        audit_df.to_excel(writer, index=False, sheet_name="Audit_Log")
        validation_df.to_excel(writer, index=False, sheet_name="Validation")
    output.seek(0)
    return output.getvalue()

def clean_dataset(source):
    df = source.copy()
    actions = []
    before_rows, before_cols = df.shape
    missing_before = int(df.isna().sum().sum())
    duplicates_before = int(df.duplicated().sum())

    # Normalize text values
    text_cols = df.select_dtypes(include=["object", "string"]).columns.tolist()
    for col in text_cols:
        df[col] = df[col].astype("string").str.strip()
        df[col] = df[col].replace("", pd.NA)
    if text_cols:
        actions.append(f"Trimmed extra spaces in {len(text_cols)} text column(s)")

    # Remove duplicate records
    duplicate_count = int(df.duplicated().sum())
    if duplicate_count:
        df = df.drop_duplicates().copy()
        actions.append(f"Removed {duplicate_count} duplicate row(s)")
    else:
        actions.append("No duplicate rows found")

    # Fill missing values
    for col in df.columns:
        if df[col].isna().any():
            if pd.api.types.is_numeric_dtype(df[col]):
                fill_value = df[col].median()
                if pd.isna(fill_value):
                    fill_value = 0
                df[col] = df[col].fillna(fill_value)
                actions.append(f"Filled missing values in '{col}' with median")
            else:
                mode_values = df[col].mode(dropna=True)
                fill_value = mode_values.iloc[0] if not mode_values.empty else "Unknown"
                df[col] = df[col].fillna(fill_value)
                actions.append(f"Filled missing values in '{col}' with most frequent value")
    missing_after = int(df.isna().sum().sum())
    return df, actions, {
        "rows_before": before_rows, "rows_after": len(df),
        "columns": before_cols, "missing_before": missing_before,
        "missing_after": missing_after, "duplicates_before": duplicates_before,
        "duplicates_removed": before_rows - len(df),
    }

def build_validation(df):
    checks = []
    checks.append({"Check": "Dataset is not empty", "Status": "PASS" if not df.empty else "FAIL",
                   "Details": f"{len(df):,} rows"})
    checks.append({"Check": "No missing values", "Status": "PASS" if df.isna().sum().sum() == 0 else "REVIEW",
                   "Details": f"{int(df.isna().sum().sum())} missing value(s)"})
    checks.append({"Check": "No duplicate rows", "Status": "PASS" if not df.duplicated().any() else "REVIEW",
                   "Details": f"{int(df.duplicated().sum())} duplicate row(s)"})
    checks.append({"Check": "At least one column", "Status": "PASS" if len(df.columns) > 0 else "FAIL",
                   "Details": f"{len(df.columns)} column(s)"})
    for col in df.columns:
        if str(col).strip() == "":
            checks.append({"Check": "Column names are not blank", "Status": "REVIEW", "Details": "Blank column name found"})
            break
    for col in df.columns:
        low = str(col).lower()
        if low in ["age", "salary", "experience"] and pd.api.types.is_numeric_dtype(df[col]):
            negatives = int((df[col] < 0).sum())
            checks.append({"Check": f"No negative values in {col}", "Status": "PASS" if negatives == 0 else "REVIEW",
                           "Details": f"{negatives} negative value(s)"})
    return pd.DataFrame(checks)

# ------------------------------------------------------------
# SIDEBAR / FILE UPLOAD
# ------------------------------------------------------------
with st.sidebar:
    st.markdown("## 🧹 Data Cleaner Agent")
    st.markdown('<div class="small-muted">AI-powered data quality workspace</div>', unsafe_allow_html=True)
    st.markdown("---")
    uploaded_file = st.file_uploader("Upload your dataset", type=["csv", "xlsx", "xls"])
    st.markdown("---")
    st.markdown("**Supported formats**")
    st.caption("CSV • Excel (.xlsx / .xls)")
    st.markdown("**Workflow**")
    st.caption("1. Upload data\n2. Review quality\n3. Clean automatically\n4. Explore insights\n5. Download report")
    st.markdown("---")
    st.caption("Built with Python • Pandas • Streamlit • Plotly")

# ------------------------------------------------------------
# HERO
# ------------------------------------------------------------
st.markdown("""
<div class="hero">
  <div class="eyebrow">AI-POWERED DATA QUALITY PLATFORM</div>
  <h1>Data Cleaner Agent</h1>
  <p>Transform messy datasets into analysis-ready data. Detect quality issues, automate common cleaning tasks, explore interactive insights, and export a complete quality report.</p>
  <span class="hero-pill">✦ Automated Cleaning</span>
  <span class="hero-pill">◈ Interactive Analytics</span>
  <span class="hero-pill">✓ Quality Validation</span>
</div>
""", unsafe_allow_html=True)

if uploaded_file is None:
    st.markdown("### Welcome to your data quality workspace")
    st.write("Upload a CSV or Excel file from the sidebar to start analyzing and cleaning your dataset.")
    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown('<div class="info-card"><h4>01 · Detect</h4><p>Identify missing values, duplicate rows, unusual values, and data-quality issues.</p></div>', unsafe_allow_html=True)
    with c2:
        st.markdown('<div class="info-card"><h4>02 · Clean</h4><p>Standardize text, remove duplicates, and intelligently fill missing values.</p></div>', unsafe_allow_html=True)
    with c3:
        st.markdown('<div class="info-card"><h4>03 · Analyze</h4><p>Explore interactive charts, smart insights, validation results, and downloadable reports.</p></div>', unsafe_allow_html=True)
    st.info("Tip: Start with a copy of your dataset. Your original uploaded data is kept unchanged in this session.")
    st.stop()

# ------------------------------------------------------------
# LOAD FILE
# ------------------------------------------------------------
try:
    if uploaded_file.name.lower().endswith(".csv"):
        try:
            original_df = pd.read_csv(uploaded_file)
        except UnicodeDecodeError:
            uploaded_file.seek(0)
            original_df = pd.read_csv(uploaded_file, encoding="latin-1")
    else:
        original_df = pd.read_excel(uploaded_file)
    if original_df.empty:
        st.error("The uploaded file has no rows. Please upload a dataset containing data.")
        st.stop()
except Exception as exc:
    st.error(f"Unable to read this file: {exc}")
    st.stop()

cleaned_df, cleaning_actions, stats = clean_dataset(original_df)
missing_report = pd.DataFrame({
    "Column": original_df.columns,
    "Missing Before": original_df.isna().sum().values,
    "Missing After": cleaned_df.isna().sum().reindex(original_df.columns).values,
    "Data Type": original_df.dtypes.astype(str).values,
})
validation_df = build_validation(cleaned_df)
audit_df = pd.DataFrame({
    "Timestamp": [datetime.now().strftime("%Y-%m-%d %H:%M:%S")] * len(cleaning_actions),
    "Action": cleaning_actions,
})
quality_score = 100.0 * (1 - cleaned_df.isna().sum().sum() / max(cleaned_df.size, 1))
quality_score = max(0, min(100, quality_score))
numeric_cols = safe_numeric_columns(cleaned_df)
categorical_cols = cleaned_df.select_dtypes(include=["object", "string", "category"]).columns.tolist()

# ------------------------------------------------------------
# OVERVIEW DASHBOARD
# ------------------------------------------------------------
st.markdown('<div class="section-label">DATA OVERVIEW</div>', unsafe_allow_html=True)
st.subheader(uploaded_file.name)
k1, k2, k3, k4, k5 = st.columns(5)
with k1: metric_card("TOTAL ROWS", f"{len(original_df):,}", "Uploaded records")
with k2: metric_card("TOTAL COLUMNS", f"{len(original_df.columns):,}", "Dataset fields")
with k3: metric_card("MISSING VALUES", f"{stats['missing_before']:,}", "Before cleaning")
with k4: metric_card("DUPLICATES REMOVED", f"{stats['duplicates_removed']:,}", "Rows removed")
with k5: metric_card("DATA COMPLETENESS", f"{quality_score:.1f}%", "After cleaning")

st.markdown("")
with st.expander("View cleaning summary", expanded=False):
    st.write(f"**Rows:** {stats['rows_before']:,} → {stats['rows_after']:,}")
    st.write(f"**Missing values:** {stats['missing_before']:,} → {stats['missing_after']:,}")
    for action in cleaning_actions:
        st.write("• " + action)

# ------------------------------------------------------------
# SEVEN MAIN TABS
# ------------------------------------------------------------
tabs = st.tabs([
    "01 · Dataset Preview",
    "02 · Cleaning Report",
    "03 · Quality Analysis",
    "04 · Visualizations",
    "05 · Smart Insights",
    "06 · Validation & Audit",
    "07 · Download Center",
])

# TAB 1: DATASET PREVIEW
with tabs[0]:
    st.subheader("Dataset Preview")
    st.caption("Compare the original dataset with the cleaned, analysis-ready version.")
    preview_choice = st.radio("Choose dataset", ["Cleaned Dataset", "Original Dataset"], horizontal=True)
    view_df = cleaned_df if preview_choice == "Cleaned Dataset" else original_df
    search_text = st.text_input("Search across rows", placeholder="Type a value to filter the preview...")
    filtered_df = view_df.copy()
    if search_text:
        mask = filtered_df.astype(str).apply(
            lambda col: col.str.contains(search_text, case=False, na=False)
        ).any(axis=1)
        filtered_df = filtered_df[mask]
    if categorical_cols:
        filter_col = st.selectbox("Optional category filter", ["No filter"] + categorical_cols)
        if filter_col != "No filter":
            options = sorted(cleaned_df[filter_col].dropna().astype(str).unique().tolist())
            selected = st.selectbox(f"Select {filter_col}", ["All"] + options)
            if selected != "All":
                filtered_df = filtered_df[filtered_df[filter_col].astype(str) == selected]
    st.caption(f"Showing {len(filtered_df):,} of {len(view_df):,} rows")
    st.dataframe(filtered_df, use_container_width=True, height=390)
    a, b = st.columns(2)
    with a:
        st.markdown("**Original data types**")
        st.dataframe(original_df.dtypes.astype(str).rename("Data Type"), use_container_width=True)
    with b:
        st.markdown("**Cleaned data types**")
        st.dataframe(cleaned_df.dtypes.astype(str).rename("Data Type"), use_container_width=True)

# TAB 2: CLEANING REPORT
with tabs[1]:
    st.subheader("Automatic Data Cleaning Report")
    st.write("The agent applies common, transparent cleaning rules. Review the actions before downloading the cleaned file.")
    for i, action in enumerate(cleaning_actions, 1):
        st.markdown(f"**{i:02d}.** {action}")
    r1, r2, r3 = st.columns(3)
    with r1: st.metric("Rows before", f"{len(original_df):,}")
    with r2: st.metric("Rows after", f"{len(cleaned_df):,}")
    with r3: st.metric("Rows removed", f"{stats['duplicates_removed']:,}")
    st.markdown("**Missing values by column**")
    st.dataframe(missing_report, use_container_width=True, hide_index=True)
    st.caption("Numeric missing values are filled with the median. Text missing values are filled with the most frequent value, or 'Unknown' when no mode exists.")

# TAB 3: QUALITY ANALYSIS
with tabs[2]:
    st.subheader("Data Quality Analysis")
    q1, q2, q3 = st.columns(3)
    with q1: st.metric("Missing before", stats["missing_before"])
    with q2: st.metric("Missing after", stats["missing_after"])
    with q3: st.metric("Completeness after", f"{quality_score:.1f}%")
    compare = pd.DataFrame({
        "Stage": ["Before cleaning", "After cleaning"],
        "Missing Values": [stats["missing_before"], stats["missing_after"]],
        "Rows": [len(original_df), len(cleaned_df)],
    })
    fig = px.bar(compare, x="Stage", y="Missing Values", color="Stage",
                 title="Missing values: before vs after", text="Missing Values",
                 color_discrete_sequence=["#3478F6", "#42D6FF"])
    st.plotly_chart(style_chart(fig), use_container_width=True)
    st.markdown("**Column-level missing value report**")
    st.dataframe(missing_report, use_container_width=True, hide_index=True)
    completeness = pd.DataFrame({
        "Column": original_df.columns,
        "Completeness (%)": [
            round(100 * (1 - cleaned_df[c].isna().mean()), 1) for c in original_df.columns
        ],
    }).sort_values("Completeness (%)")
    fig2 = px.bar(completeness, x="Completeness (%)", y="Column", orientation="h",
                  title="Data completeness by column", color="Completeness (%)",
                  color_continuous_scale=["#3478F6", "#42D6FF"], range_x=[0, 100])
    st.plotly_chart(style_chart(fig2, max(360, 45 * len(completeness))), use_container_width=True)

# TAB 4: VISUALIZATIONS
with tabs[3]:
    st.subheader("Interactive Data Visualizations")
    st.caption("Choose fields to explore patterns in your cleaned dataset.")
    if numeric_cols:
        left, right = st.columns(2)
        with left:
            num_col = st.selectbox("Numerical field", numeric_cols, key="main_num")
            fig = px.histogram(cleaned_df, x=num_col, nbins=25, marginal="box",
                               title=f"Distribution of {num_col}",
                               color_discrete_sequence=["#3478F6"])
            st.plotly_chart(style_chart(fig), use_container_width=True)
        with right:
            fig = px.box(cleaned_df, y=num_col, points="outliers",
                         title=f"Outlier view · {num_col}",
                         color_discrete_sequence=["#42D6FF"])
            st.plotly_chart(style_chart(fig), use_container_width=True)

        if len(numeric_cols) >= 2:
            st.markdown("**Relationship analysis**")
            xcol, ycol = st.columns(2)
            with xcol: x_axis = st.selectbox("X-axis", numeric_cols, index=0, key="scatter_x")
            with ycol: y_axis = st.selectbox("Y-axis", numeric_cols, index=min(1, len(numeric_cols)-1), key="scatter_y")
            fig = px.scatter(cleaned_df, x=x_axis, y=y_axis, trendline=None,
                             title=f"{y_axis} vs {x_axis}",
                             color_discrete_sequence=["#42D6FF"], opacity=.78)
            st.plotly_chart(style_chart(fig), use_container_width=True)

        if len(numeric_cols) >= 2:
            corr = cleaned_df[numeric_cols].corr(numeric_only=True)
            fig = px.imshow(corr, text_auto=".2f", aspect="auto",
                            title="Numerical correlation matrix",
                            color_continuous_scale="Blues", zmin=-1, zmax=1)
            st.plotly_chart(style_chart(fig, 430), use_container_width=True)
    else:
        st.info("No numerical columns were detected for numerical visualizations.")

    if categorical_cols:
        st.markdown("**Category analysis**")
        cat_col = st.selectbox("Categorical field", categorical_cols, key="category_chart")
        top_counts = cleaned_df[cat_col].astype(str).value_counts().head(15).reset_index()
        top_counts.columns = [cat_col, "Records"]
        fig = px.bar(top_counts, x=cat_col, y="Records", title=f"Top categories · {cat_col}",
                     color="Records", color_continuous_scale=["#2867E8", "#42D6FF"], text="Records")
        st.plotly_chart(style_chart(fig), use_container_width=True)
    else:
        st.info("No categorical columns were detected for category analysis.")

    if "department" in [str(c).lower() for c in cleaned_df.columns] and "salary" in [str(c).lower() for c in cleaned_df.columns]:
        dept_col = next(c for c in cleaned_df.columns if str(c).lower() == "department")
        sal_col = next(c for c in cleaned_df.columns if str(c).lower() == "salary")
        if pd.api.types.is_numeric_dtype(cleaned_df[sal_col]):
            dept_salary = cleaned_df.groupby(dept_col, dropna=False)[sal_col].mean().reset_index()
            dept_salary.columns = ["Department", "Average Salary"]
            fig = px.bar(dept_salary, x="Department", y="Average Salary",
                         title="Average salary by department",
                         color="Average Salary", color_continuous_scale=["#3478F6", "#42D6FF"])
            st.plotly_chart(style_chart(fig), use_container_width=True)

    if "city" in [str(c).lower() for c in cleaned_df.columns]:
        city_col = next(c for c in cleaned_df.columns if str(c).lower() == "city")
        city_counts = cleaned_df[city_col].astype(str).value_counts().head(12).reset_index()
        city_counts.columns = ["City", "Employees / Records"]
        fig = px.pie(city_counts, names="City", values="Employees / Records",
                     hole=.55, title="Record distribution by city",
                     color_discrete_sequence=px.colors.sequential.Blues_r)
        st.plotly_chart(style_chart(fig), use_container_width=True)

# TAB 5: SMART INSIGHTS
with tabs[4]:
    st.subheader("Smart Insights & Recommendations")
    st.caption("Rule-based observations generated from the uploaded dataset.")
    if numeric_cols:
        selected_num = st.selectbox("Select numerical field for outlier scan", numeric_cols, key="outlier_col")
        series = cleaned_df[selected_num].dropna()
        if len(series) >= 4:
            q1v, q3v = series.quantile(.25), series.quantile(.75)
            iqr = q3v - q1v
            lower, upper = q1v - 1.5 * iqr, q3v + 1.5 * iqr
            outliers = cleaned_df[(cleaned_df[selected_num] < lower) | (cleaned_df[selected_num] > upper)]
            o1, o2, o3 = st.columns(3)
            with o1: st.metric("Potential outliers", f"{len(outliers):,}")
            with o2: st.metric("Lower threshold", f"{lower:,.2f}")
            with o3: st.metric("Upper threshold", f"{upper:,.2f}")
            if not outliers.empty:
                st.dataframe(outliers, use_container_width=True, hide_index=True)
            else:
                st.success("No potential outliers were detected using the IQR method.")
        else:
            st.info("At least four non-empty numeric values are needed for the IQR outlier scan.")

    insights = []
    if stats["missing_before"] > 0:
        insights.append(f"Your original dataset contained {stats['missing_before']} missing value(s); the cleaning process reduced this to {stats['missing_after']}.")
    else:
        insights.append("The uploaded dataset did not contain missing values.")
    if stats["duplicates_removed"] > 0:
        insights.append(f"{stats['duplicates_removed']} duplicate row(s) were removed to reduce repeated records.")
    else:
        insights.append("No duplicate records were found.")
    insights.append(f"The cleaned dataset contains {len(cleaned_df):,} rows and {len(cleaned_df.columns):,} columns.")
    for item in insights:
        st.markdown(f"• {item}")
    st.markdown("**Recommended next steps**")
    recommendations = [
        "Review potential outliers with domain knowledge before deleting or changing them.",
        "Confirm that median and most-frequent-value imputation are suitable for your business context.",
        "Check date formats, category spelling, and business-specific rules before using the data for reporting.",
        "Keep the original dataset as a reference and document any manual changes.",
    ]
    for rec in recommendations:
        st.markdown(f"✓ {rec}")

# TAB 6: VALIDATION & AUDIT
with tabs[5]:
    st.subheader("Validation & Audit Trail")
    pass_count = int((validation_df["Status"] == "PASS").sum())
    review_count = int((validation_df["Status"] == "REVIEW").sum())
    fail_count = int((validation_df["Status"] == "FAIL").sum())
    v1, v2, v3 = st.columns(3)
    with v1: st.metric("Passed", pass_count)
    with v2: st.metric("Needs review", review_count)
    with v3: st.metric("Failed", fail_count)
    st.markdown("**Validation checks**")
    st.dataframe(validation_df, use_container_width=True, hide_index=True)
    st.markdown("**Cleaning audit log**")
    st.dataframe(audit_df, use_container_width=True, hide_index=True)
    st.caption("Validation checks are general-purpose checks, not a substitute for domain-specific data governance rules.")

# TAB 7: DOWNLOAD CENTER
with tabs[6]:
    st.subheader("Download Center")
    st.write("Export your cleaned dataset or a multi-sheet Excel quality report.")
    csv_bytes = cleaned_df.to_csv(index=False).encode("utf-8-sig")
    excel_bytes = make_excel_report(original_df, cleaned_df, missing_report, audit_df, validation_df)
    d1, d2 = st.columns(2)
    with d1:
        st.markdown('<div class="info-card"><h4>Cleaned CSV</h4><p>Download the cleaned dataset in CSV format for use in Excel, SQL, Python, or Power BI.</p></div>', unsafe_allow_html=True)
        st.download_button(
            "⬇ Download Cleaned CSV", data=csv_bytes,
            file_name="cleaned_dataset.csv", mime="text/csv", use_container_width=True
        )
    with d2:
        st.markdown('<div class="info-card"><h4>Complete Excel Report</h4><p>Includes cleaned data, original data, missing-value report, audit log, and validation results.</p></div>', unsafe_allow_html=True)
        st.download_button(
            "⬇ Download Excel Report", data=excel_bytes,
            file_name="data_quality_report.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            use_container_width=True
        )
    st.markdown("---")
    st.caption("Always review the cleaned output and confirm that the automated rules match your project requirements.")

st.markdown("---")
st.markdown(
    '<div style="text-align:center;color:#829AB9;font-size:12px;padding:8px 0;">'
    'DATA CLEANER AGENT · Built with Python, Pandas, Streamlit & Plotly</div>',
    unsafe_allow_html=True,
)
