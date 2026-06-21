import streamlit as st
import streamlit.components.v1 as components
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import os
import importlib.util

# =====================================
# PAGE CONFIGURATION & INJECTED STYLES
# =====================================
st.set_page_config(
    page_title="NASSAU CANDY - PROFITABILITY DASHBOARD",
    page_icon="🍬",
    layout="wide"
)

# =====================================
# THEME STATE (Light / Dark)
# =====================================
if "dark_mode" not in st.session_state:
    st.session_state.dark_mode = False

# Toggle is rendered at the very top of the sidebar so it's the first thing visible
with st.sidebar:
    st.session_state.dark_mode = st.toggle(
        "🌙 Dark Mode",
        value=st.session_state.dark_mode,
        key="dark_mode_toggle"
    )

DARK = st.session_state.dark_mode

# Full color palette for both themes — every custom-styled element (CSS, inline HTML,
# and Plotly charts) pulls from this single source so light/dark stay in sync everywhere,
# not just on native buttons.
if DARK:
    PALETTE = {
        "app_bg": "linear-gradient(135deg, #0F172A 0%, #111827 50%, #0B1220 100%)",
        "sidebar_bg": "rgba(17, 24, 39, 0.97)",
        "sidebar_border": "rgba(13, 148, 136, 0.35)",
        "card_bg": "#1A2332",
        "card_border": "rgba(13, 148, 136, 0.25)",
        "header_bg": "linear-gradient(135deg, #16213A 0%, #14283A 50%, #122A2E 100%)",
        "header_border": "rgba(13, 148, 136, 0.45)",
        "text_primary": "#E2E8F0",
        "text_secondary": "#94A3B8",
        "text_muted": "#64748B",
        "heading_color": "#F1F5F9",
        "accent_teal": "#2DD4BF",
        "accent_teal_dark": "#0D9488",
        "accent_amber": "#FBBF24",
        "accent_indigo": "#818CF8",
        "accent_emerald": "#34D399",
        "input_bg": "#0F172A",
        "input_border": "rgba(45, 212, 191, 0.4)",
        "gridline": "rgba(148, 163, 184, 0.15)",
        "tab_bg": "rgba(255, 255, 255, 0.05)",
        "tab_text": "#94A3B8",
        "hover_bg": "rgba(45, 212, 191, 0.12)",
        "kpi_revenue_bg": "rgba(13, 148, 136, 0.15)",
        "kpi_profit_bg": "rgba(16, 185, 129, 0.15)",
        "kpi_margin_bg": "rgba(245, 158, 11, 0.15)",
        "kpi_units_bg": "rgba(99, 102, 241, 0.15)",
        "insight_bg": "#1A2332",
        "divider": "rgba(148, 163, 184, 0.2)",
    }
else:
    PALETTE = {
        "app_bg": "linear-gradient(135deg, #EAEFEF 0%, #DFE6E5 50%, #D5DFDC 100%)",
        "sidebar_bg": "rgba(241, 248, 247, 0.97)",
        "sidebar_border": "rgba(13, 148, 136, 0.18)",
        "card_bg": "#F7FAF9",
        "card_border": "rgba(13, 148, 136, 0.15)",
        "header_bg": "linear-gradient(135deg, #FFFFFF 0%, #F0FDF4 50%, #ECFDF5 100%)",
        "header_border": "rgba(13, 148, 136, 0.3)",
        "text_primary": "#1E293B",
        "text_secondary": "#475569",
        "text_muted": "#64748B",
        "heading_color": "#1E293B",
        "accent_teal": "#0D9488",
        "accent_teal_dark": "#0F766E",
        "accent_amber": "#F59E0B",
        "accent_indigo": "#6366F1",
        "accent_emerald": "#10B981",
        "input_bg": "#FFFFFF",
        "input_border": "rgba(13, 148, 136, 0.35)",
        "gridline": "rgba(148, 163, 184, 0.12)",
        "tab_bg": "rgba(15, 23, 42, 0.05)",
        "tab_text": "#475569",
        "hover_bg": "rgba(13, 148, 136, 0.08)",
        "kpi_revenue_bg": "rgba(240, 253, 250, 0.8)",
        "kpi_profit_bg": "rgba(240, 253, 244, 0.8)",
        "kpi_margin_bg": "rgba(254, 252, 232, 0.8)",
        "kpi_units_bg": "rgba(245, 243, 255, 0.8)",
        "insight_bg": "#FFFFFF",
        "divider": "#F1F5F9",
    }

# Custom premium styling injection — fully theme-aware via PALETTE (Light Sage/Teal or Dark)
st.markdown(f"""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Outfit:wght@400;500;600;700;800&display=swap');
    


    /* ── Dark Mode Toggle ─────────────────────────────────────────── */

    /* Wrapper box around the entire toggle widget */
    [data-testid="stSidebar"] [data-testid="stToggle"] {{
        padding: 10px 12px !important;
        border: 2px solid {PALETTE['accent_teal_dark']} !important;
        border-radius: 14px !important;
        background: {PALETTE['kpi_revenue_bg']} !important;
        margin-bottom: 12px !important;
        transition: border-color 0.2s ease, box-shadow 0.2s ease !important;
    }}

    [data-testid="stSidebar"] [data-testid="stToggle"]:hover {{
        border-color: {PALETTE['accent_teal']} !important;
        box-shadow: 0 0 0 3px rgba(13, 148, 136, 0.18) !important;
    }}

    /* The pill-shaped switch track */
    [data-testid="stSidebar"] [data-testid="stToggle"] label {{
        border: 2px solid {PALETTE['accent_teal_dark']} !important;
        border-radius: 20px !important;
    }}

    /* Switch track when ON (checked) */
    [data-testid="stSidebar"] [data-testid="stToggle"] input:checked + div,
    [data-testid="stSidebar"] [data-testid="stToggle"] [data-checked="true"] {{
        background-color: {PALETTE['accent_teal_dark']} !important;
    }}

    /* Toggle label text */
    [data-testid="stSidebar"] [data-testid="stToggle"] p {{
        color: {PALETTE['accent_teal_dark']} !important;
        font-weight: 700 !important;
        font-size: 15px !important;
    }}

            
    /* Background Gradient for App */
    .stApp {{
        background: {PALETTE['app_bg']} !important;
    }}
    
    /* Global Styles */
    .main .block-container {{
        padding-top: 1.2rem;
        padding-bottom: 2rem;
        max-width: 95%;
    }}
    
    html, body, [class*="css"] {{
        font-family: 'Inter', sans-serif;
    }}
    
    h1, h2, h3, h4, h5, h6 {{
        font-family: 'Outfit', sans-serif;
        color: {PALETTE['heading_color']};
        font-weight: 700;
    }}

    /* Body text in the main area (markdown, captions, etc.) so dark mode never leaves
       default-themed text invisible against our custom card backgrounds */
    .main p, .main li, .main span:not([data-baseweb]) {{
        color: {PALETTE['text_primary']};
    }}

    /* st.caption renders as small muted text — give it an explicit, theme-aware color
       so it never ends up the same as the card background behind it */
    .main [data-testid="stCaptionContainer"],
    .main [data-testid="stCaptionContainer"] p,
    .main small {{
        color: {PALETTE['text_secondary']} !important;
        opacity: 1 !important;
    }}
    
    /* Highlighted Header Banner styling */
    .header-banner {{
        background: {PALETTE['header_bg']} !important;
        border: 1.5px solid {PALETTE['header_border']} !important;
        border-radius: 16px !important;
        padding: 24px 30px !important;
        margin-bottom: 25px !important;
        box-shadow: 0 10px 25px -5px rgba(13, 148, 136, 0.12), 0 8px 10px -6px rgba(13, 148, 136, 0.06) !important;
        position: relative;
        overflow: hidden;
    }}
    /* Multi-color top accent line for header banner */
    .header-banner::before {{
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        width: 100%;
        height: 6px;
        background: linear-gradient(90deg, #0D9488 0%, #10B981 33%, #F59E0B 66%, #6366F1 100%);
    }}

    /* Section Cards - style all standard streamlit bordered containers to look like section cards */
    div[data-testid="stVerticalBlockBorderWrapper"] {{
        background-color: {PALETTE['card_bg']} !important;
        border: 1px solid {PALETTE['card_border']} !important;
        border-top: 4px solid {PALETTE['accent_teal']} !important; /* Teal top accent */
        border-radius: 16px !important;
        padding: 22px !important;
        box-shadow: 0 4px 10px -2px rgba(15, 23, 42, 0.05) !important;
        margin-bottom: 20px !important;
    }}
    
    /* Section Headers */
    .section-title {{
        font-family: 'Outfit', sans-serif;
        font-weight: 700;
        font-size: 1.15rem;
        color: {PALETTE['accent_teal_dark']};
        margin-top: 0;
        margin-bottom: 12px;
        border-bottom: 1px solid {PALETTE['divider']};
        padding-bottom: 8px;
        display: flex;
        align-items: center;
        gap: 8px;
    }}

    /* Metric Cards Grid with custom category colors */
    .kpi-card {{
        background: {PALETTE['card_bg']} !important;
        border-radius: 14px !important;
        padding: 20px !important;
        box-shadow: 0 6px 12px -3px rgba(15, 23, 42, 0.04) !important;
        transition: transform 0.22s cubic-bezier(0.4, 0, 0.2, 1), box-shadow 0.22s cubic-bezier(0.4, 0, 0.2, 1), border-color 0.22s ease !important;
        margin-bottom: 12px;
        display: flex;
        flex-direction: column;
        justify-content: space-between;
    }}
    
    /* Hover effects */
    .kpi-card:hover {{
        transform: translateY(-4px);
        box-shadow: 0 16px 20px -5px rgba(13, 148, 136, 0.08) !important;
    }}

    /* Category Specific Card Borders & Colors */
    .kpi-revenue {{
        border: 1px solid rgba(13, 148, 136, 0.12) !important;
        border-left: 5px solid {PALETTE['accent_teal']} !important;
        background: {PALETTE['kpi_revenue_bg']} !important;
    }}
    .kpi-revenue:hover {{
        border-color: rgba(13, 148, 136, 0.3) !important;
    }}
    
    .kpi-profit {{
        border: 1px solid rgba(16, 185, 129, 0.12) !important;
        border-left: 5px solid {PALETTE['accent_emerald']} !important;
        background: {PALETTE['kpi_profit_bg']} !important;
    }}
    .kpi-profit:hover {{
        border-color: rgba(16, 185, 129, 0.3) !important;
    }}
    
    .kpi-margin {{
        border: 1px solid rgba(245, 158, 11, 0.12) !important;
        border-left: 5px solid {PALETTE['accent_amber']} !important;
        background: {PALETTE['kpi_margin_bg']} !important;
    }}
    .kpi-margin:hover {{
        border-color: rgba(245, 158, 11, 0.3) !important;
    }}
    
    .kpi-units {{
        border: 1px solid rgba(99, 102, 241, 0.12) !important;
        border-left: 5px solid {PALETTE['accent_indigo']} !important;
        background: {PALETTE['kpi_units_bg']} !important;
    }}
    .kpi-units:hover {{
        border-color: rgba(99, 102, 241, 0.3) !important;
    }}

    .kpi-header {{
        font-size: 0.76rem;
        font-weight: 700;
        color: {PALETTE['text_secondary']};
        text-transform: uppercase;
        letter-spacing: 0.08em;
        margin-bottom: 6px;
    }}
    
    .kpi-val {{
        font-family: 'Outfit', sans-serif;
        font-size: 1.8rem;
        font-weight: 700;
        color: {PALETTE['heading_color']};
        line-height: 1.1;
    }}
    
    /* Sidebar styling */
    [data-testid="stSidebar"] {{
        background-color: {PALETTE['sidebar_bg']} !important;
        backdrop-filter: blur(10px);
        border-right: 1px solid {PALETTE['sidebar_border']} !important;
    }}

    /* Sidebar collapse/expand arrow icon — explicit high-contrast color in both themes.
       Default Streamlit styling renders this at low opacity, which can read as "missing"
       against our custom sidebar background. */
    [data-testid="stSidebarCollapseButton"],
    [data-testid="stSidebarCollapseButton"] button {{
        opacity: 1 !important;
    }}
    [data-testid="stSidebarCollapseButton"] span,
    [data-testid="stSidebarCollapseButton"] [data-testid="stIconMaterial"] {{
        color: {PALETTE['accent_teal_dark']} !important;
        opacity: 20 !important;
        font-size: 1.4rem !important;
    }}
    [data-testid="stSidebarCollapseButton"] button:hover span {{
        color: {PALETTE['accent_teal']} !important;
    }}
    /* The little arrow that re-opens a collapsed sidebar (sits in the main header area) */
    [data-testid="stExpandSidebarButton"] span,
    [data-testid="stExpandSidebarButton"] [data-testid="stIconMaterial"] {{
        color: {PALETTE['accent_teal_dark']} !important;
        opacity: 1 !important;
    }}
    
    /* Sidebar text — use targeted selectors (avoid * which breaks inputs & tab content) */
    [data-testid="stSidebar"] label,
    [data-testid="stSidebar"] .stMarkdown p,
    [data-testid="stSidebar"] .stMarkdown span,
    [data-testid="stSidebar"] .stMarkdown li,
    [data-testid="stSidebar"] .stSelectbox label,
    [data-testid="stSidebar"] .stSlider label,
    [data-testid="stSidebar"] .stTextInput label,
    [data-testid="stSidebar"] .stDateInput label,
    [data-testid="stSidebar"] span[data-baseweb],
    [data-testid="stSidebar"] p,
    [data-testid="stSidebar"] div.stSelectbox > div,
    [data-testid="stSidebar"] .stSlider span {{
        color: {PALETTE['text_primary']} !important;
    }}
    [data-testid="stSidebar"] h3 {{
        color: {PALETTE['accent_teal_dark']} !important;
    }}
    [data-testid="stSidebarContent"] {{
        color: {PALETTE['text_primary']} !important;
    }}
    
    /* Sidebar text inputs — ensure typed text and placeholder are visible, with a clearly
       visible caret so the cursor position is never ambiguous */
    [data-testid="stSidebar"] input[type="text"],
    [data-testid="stSidebar"] input[type="search"],
    [data-testid="stSidebar"] textarea {{
        color: {PALETTE['text_primary']} !important;
        background-color: {PALETTE['input_bg']} !important;
        border: 1.5px solid {PALETTE['input_border']} !important;
        border-radius: 8px !important;
        caret-color: {PALETTE['accent_teal']} !important;
    }}
    [data-testid="stSidebar"] input::placeholder {{
        color: {PALETTE['text_muted']} !important;
        opacity: 1 !important;
    }}
    [data-testid="stSidebar"] input:focus {{
        border-color: {PALETTE['accent_teal']} !important;
        box-shadow: 0 0 0 3px rgba(13, 148, 136, 0.15) !important;
        outline: none !important;
        caret-color: {PALETTE['accent_teal']} !important;
    }}

    /* Date range picker — restyled as a dark, rounded "from / to" card (matches the
       requested reference look) regardless of overall app theme, since it reads well
       either way and gives the date filter a distinct, code-style identity */
    [data-testid="stSidebar"] [data-testid="stDateInput"] > div > div {{
        background-color: #111827 !important;
        border: 1.5px solid rgba(45, 212, 191, 0.35) !important;
        border-radius: 12px !important;
    }}
    [data-testid="stSidebar"] [data-testid="stDateInput"] input {{
        background-color: #111827 !important;
        color: #E2E8F0 !important;
        font-family: 'JetBrains Mono', 'Courier New', monospace !important;
        caret-color: #2DD4BF !important;
        border: none !important;
    }}
    [data-testid="stSidebar"] [data-testid="stDateInput"] input::placeholder {{
        color: #64748B !important;
    }}
    [data-testid="stSidebar"] [data-testid="stDateInput"] svg {{
        fill: #2DD4BF !important;
    }}

    /* Sidebar buttons (e.g. Export Filtered Data CSV) — keep text readable in every state,
       including hover/focus/active, so the label never disappears on interaction */
    [data-testid="stSidebar"] .stDownloadButton button,
    [data-testid="stSidebar"] .stButton button {{
        color: #FFFFFF !important;
        background-color: {PALETTE['accent_teal']} !important;
        border: 1.5px solid {PALETTE['accent_teal']} !important;
        font-weight: 600 !important;
        border-radius: 8px !important;
        transition: all 0.2s ease !important;
    }}
    [data-testid="stSidebar"] .stDownloadButton button p,
    [data-testid="stSidebar"] .stButton button p,
    [data-testid="stSidebar"] .stDownloadButton button span,
    [data-testid="stSidebar"] .stButton button span {{
        color: #FFFFFF !important;
    }}
    [data-testid="stSidebar"] .stDownloadButton button:hover,
    [data-testid="stSidebar"] .stButton button:hover {{
        background-color: {PALETTE['accent_teal_dark']} !important;
        border-color: {PALETTE['accent_teal_dark']} !important;
        color: #FFFFFF !important;
    }}
    [data-testid="stSidebar"] .stDownloadButton button:focus,
    [data-testid="stSidebar"] .stButton button:focus,
    [data-testid="stSidebar"] .stDownloadButton button:active,
    [data-testid="stSidebar"] .stButton button:active {{
        color: #FFFFFF !important;
        background-color: {PALETTE['accent_teal_dark']} !important;
        border-color: {PALETTE['accent_teal_dark']} !important;
        box-shadow: 0 0 0 3px rgba(13, 148, 136, 0.25) !important;
    }}

    /* Dark mode toggle label readability */
    [data-testid="stSidebar"] [data-testid="stWidgetLabel"] p {{
        color: {PALETTE['text_primary']} !important;
        font-weight: 600 !important;
    }}
    
    /* Tabs custom styling as floating pills */
    .stTabs [data-baseweb="tab-list"] {{
        gap: 10px;
        border-bottom: none;
        background-color: {PALETTE['tab_bg']};
        padding: 6px;
        border-radius: 12px;
        margin-bottom: 20px;
        display: inline-flex;
    }}
    
    .stTabs [data-baseweb="tab"] {{
        background-color: transparent !important;
        border: none !important;
        border-radius: 8px !important;
        color: {PALETTE['tab_text']} !important;
        padding: 8px 20px !important;
        font-family: 'Outfit', sans-serif !important;
        font-weight: 600 !important;
        transition: all 0.2s ease !important;
    }}
    .stTabs [data-baseweb="tab"] p {{
        color: inherit !important;
    }}
    .stTabs [data-baseweb="tab"]:hover {{
        color: {PALETTE['accent_teal']} !important;
        background-color: {PALETTE['hover_bg']} !important;
    }}
    .stTabs [aria-selected="true"] {{
        background-color: {PALETTE['accent_teal']} !important;
        color: #FFFFFF !important;
        box-shadow: 0 4px 6px -1px rgba(13, 148, 136, 0.2) !important;
    }}
    
    /* Business Insight Card styling */
    .insight-box {{
        background-color: {PALETTE['insight_bg']} !important;
        border: 1px solid {PALETTE['card_border']} !important;
        border-left: 5px solid {PALETTE['accent_teal']} !important;
        padding: 16px !important;
        border-radius: 8px !important;
        box-shadow: 0 4px 6px -1px rgba(0,0,0,0.02) !important;
        margin-bottom: 12px !important;
    }}
    .insight-title {{
        font-weight: 700;
        color: {PALETTE['accent_teal_dark']};
        font-family: 'Outfit', sans-serif;
        font-size: 1rem;
        margin-bottom: 4px;
    }}
    .insight-text {{
        color: {PALETTE['text_primary']};
        font-size: 0.85rem;
        line-height: 1.45;
    }}

    /* Dataframe / table readability in dark mode */
    [data-testid="stDataFrame"] {{
        color: {PALETTE['text_primary']};
    }}
</style>
""", unsafe_allow_html=True)

# ── JavaScript: apply a visible border-box around the Dark Mode toggle ──────
# Pure CSS selectors for the toggle widget are fragile across Streamlit
# versions. This JS snippet walks the real DOM, finds the sidebar checkbox
# (which backs st.toggle), climbs to its widget container, and injects
# inline styles directly — guaranteed to work regardless of testid names.
_toggle_border_color = PALETTE['accent_teal_dark']
_toggle_bg = "rgba(13,148,136,0.10)" if DARK else "rgba(13,148,136,0.07)"
components.html(f"""
<script>
(function() {{
    var borderColor = "{_toggle_border_color}";
    var bgColor     = "{_toggle_bg}";

    function styleToggle() {{
        try {{
            var doc = window.parent.document;
            var sidebar = doc.querySelector('[data-testid="stSidebar"]');
            if (!sidebar) return;

            // The toggle renders as <input type="checkbox"> inside the sidebar
            var checkboxes = sidebar.querySelectorAll('input[type="checkbox"]');
            checkboxes.forEach(function(cb) {{
                // Walk up to find the widget-level container (has a data-testid)
                var el = cb.parentElement;
                for (var i = 0; i < 6; i++) {{
                    if (!el) break;
                    var tid = el.getAttribute('data-testid');
                    if (tid && (tid === 'stToggle' || tid === 'stCheckbox' || tid === 'element-container')) {{
                        el.style.border          = '2.5px solid ' + borderColor;
                        el.style.borderRadius    = '14px';
                        el.style.padding         = '10px 14px';
                        el.style.background      = bgColor;
                        el.style.marginBottom    = '14px';
                        el.style.boxSizing       = 'border-box';
                        el.style.transition      = 'box-shadow 0.2s ease, border-color 0.2s ease';
                        el.onmouseenter = function(){{ this.style.boxShadow = '0 0 0 3px rgba(13,148,136,0.18)'; }};
                        el.onmouseleave = function(){{ this.style.boxShadow = 'none'; }};
                        return; // stop climbing once found
                    }}
                    el = el.parentElement;
                }}
            }});
        }} catch(e) {{ /* cross-origin safety */ }}
    }}

    // Retry a few times to handle Streamlit's async rendering
    setTimeout(styleToggle, 100);
    setTimeout(styleToggle, 500);
    setTimeout(styleToggle, 1500);
}})();
</script>
""", height=0)



# =====================================
# DATA STORAGE & CACHED INGESTION
# =====================================
@st.cache_data
def load_data():
    csv_path = "data/NCDLatest.csv"
    if not os.path.exists(csv_path):
        csv_path = os.path.join(os.path.dirname(__file__), "..", "data", "NCDLatest.csv")
    
    data = pd.read_csv(csv_path)
    data['order_date'] = pd.to_datetime(data['order_date'])
    return data

with st.spinner("🍬 Ingesting Sweet Insight Database..."):
    df_raw = load_data()


# =====================================
# HEADER SECTION
# =====================================
# Programmatic custom brand SVG logo + Highlighted Header Banner
header_html = f"""
<div class="header-banner">
    <div style="display: flex; align-items: center; justify-content: space-between; flex-wrap: wrap; gap: 15px;">
        <div style="display: flex; align-items: center; gap: 15px;">
            <svg width="200" height="55" viewBox="0 0 220 50" fill="none" xmlns="http://www.w3.org/2000/svg">
                <path d="M14 25C14 19.5 9.5 15 4 15V35C9.5 35 14 30.5 14 25Z" fill="{PALETTE['accent_teal']}"/>
                <path d="M36 25C36 30.5 40.5 35 46 35V15C40.5 15 36 19.5 36 25Z" fill="{PALETTE['accent_teal']}"/>
                <rect x="12" y="15" width="26" height="20" rx="3" fill="{PALETTE['accent_teal']}"/>
                <circle cx="25" cy="25" r="7" fill="{PALETTE['accent_amber']}"/>
                <text x="56" y="26" font-family="'Outfit', sans-serif" font-size="19" font-weight="800" fill="{PALETTE['heading_color']}" letter-spacing="0.5">NASSAU  </text>
                <text x="141" y="26" font-family="'Outfit', sans-serif" font-size="19" font-weight="800" fill="{PALETTE['accent_teal']}" letter-spacing="0.5"> CANDY</text>
                <text x="56" y="41" font-family="'Inter', sans-serif" font-size="9" font-weight="600" fill="{PALETTE['text_muted']}" letter-spacing="1.5">PROFITABILITY DASHBOARD</text>
            </svg>
        </div>
        <div style="text-align: right; min-width: 280px;">
            <h1 style="margin: 0; font-family: 'Outfit', sans-serif; font-weight: 800; color: {PALETTE['accent_teal_dark']}; font-size: 2.1rem; line-height: 1.1;">Nassau Candy Distributor Analysis Dashboard</h1>
            <p style="margin: 3px 0 0 0; font-family: 'Inter', sans-serif; color: {PALETTE['text_secondary']}; font-size: 0.95rem; font-weight: 500;">Product Profitability, Division Performance,
Cost Analysis & Profit Concentration</p>
        </div>
    </div>
</div>
"""
st.markdown(header_html, unsafe_allow_html=True)


# =====================================
# SIDEBAR FILTERS
# =====================================
st.sidebar.markdown(f'<div style="margin-top: -30px; margin-bottom: 15px;"><h3 style="color:{PALETTE["accent_teal_dark"]}; font-family:\'Outfit\'; border-bottom: 2px solid {PALETTE["divider"]}; padding-bottom: 10px;">Dashboard Filters</h3></div>', unsafe_allow_html=True)



# Select Division filter
selected_division = st.sidebar.selectbox(
    "Choose Division",
    ["All"] + sorted(list(df_raw['division'].unique()))
)

# Minimum Margin slider
margin_filter = st.sidebar.slider(
    "Minimum Margin %",
    min_value=0,
    max_value=100,
    value=0
)

# Product search filter
search_product = st.sidebar.text_input(
    "Search Product Name"
)

# Show Top N selection
show_top_n = st.sidebar.selectbox(
    "Limit Chart Items (Top N)",
    [5, 10, 15, 20],
    index=1
)

# Date range selection
min_date = df_raw['order_date'].min().date()
max_date = df_raw['order_date'].max().date()

date_range = st.sidebar.date_input(
    "Select Date Range",
    [min_date, max_date],
    min_value=min_date,
    max_value=max_date
)


# =====================================
# FILTER EXECUTION
# =====================================
df = df_raw.copy()

# Date range filter execution
if isinstance(date_range, (list, tuple)) and len(date_range) == 2:
    start_date, end_date = date_range
    df = df[(df['order_date'].dt.date >= start_date) & (df['order_date'].dt.date <= end_date)]
elif isinstance(date_range, (list, tuple)) and len(date_range) == 1:
    start_date = date_range[0]
    df = df[df['order_date'].dt.date >= start_date]

# Division filter execution
if selected_division != "All":
    df = df[df['division'] == selected_division]

# Margin filter execution
df = df[df['gross_margin_pct'] >= margin_filter]

# Search filter execution
if search_product:
    df = df[df['product_name'].str.contains(search_product, case=False, na=False)]


# =====================================
# DYNAMIC KPI CALCULATIONS
# =====================================
if not df.empty:
    total_revenue = df['sales'].sum()
    total_profit = df['gross_profit'].sum()
    avg_margin = (total_profit / total_revenue * 100) if total_revenue > 0 else 0.0
    total_units = df['units'].sum()
else:
    total_revenue = 0.0
    total_profit = 0.0
    avg_margin = 0.0
    total_units = 0

# Add export button to the sidebar
csv_data = df.to_csv(index=False).encode('utf-8')
st.sidebar.markdown("---")
st.sidebar.download_button(
    label="📥 Export Filtered Data (CSV)",
    data=csv_data,
    file_name='sweet_insight_report.csv',
    mime='text/csv',
    use_container_width=True
)


# =====================================
# KPI METRICS SECTION (LIGHT CATEGORIES)
# =====================================
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown(f"""
    <div class="kpi-card kpi-revenue">
        <div class="kpi-header">Total Revenue</div>
        <div class="kpi-val">${total_revenue:,.2f}</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="kpi-card kpi-profit">
        <div class="kpi-header">Gross Profit</div>
        <div class="kpi-val">${total_profit:,.2f}</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class="kpi-card kpi-margin">
        <div class="kpi-header">Weighted Margin</div>
        <div class="kpi-val">{avg_margin:.2f}%</div>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown(f"""
    <div class="kpi-card kpi-units">
        <div class="kpi-header">Total Units Sold</div>
        <div class="kpi-val">{total_units:,}</div>
    </div>
    """, unsafe_allow_html=True)


# =====================================
# CHART THEMING FUNCTION (THEME-AWARE)
# =====================================
def customize_plotly_chart(fig):
    fig.update_layout(
        font_family="Inter",
        font_color=PALETTE["text_secondary"],
        title_font_family="Outfit",
        title_font_size=15,
        title_font_color=PALETTE["accent_teal_dark"],
        title_font_weight="bold",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        xaxis=dict(
            gridcolor=PALETTE["gridline"],
            title_font_size=11,
            title_font_color=PALETTE["text_secondary"],
            tickfont_color=PALETTE["text_secondary"]
        ),
        yaxis=dict(
            gridcolor=PALETTE["gridline"],
            title_font_size=11,
            title_font_color=PALETTE["text_secondary"],
            tickfont_color=PALETTE["text_secondary"]
        ),
        legend=dict(
            font_size=10,
            font_color=PALETTE["text_secondary"]
        ),
        hoverlabel=dict(
            bgcolor=PALETTE["card_bg"],
            font_size=12,
            font_family="Inter",
            font_color=PALETTE["text_primary"]
        ),
        margin=dict(t=45, b=45, l=45, r=45)
    )
    return fig



# =====================================
# TABS INTERFACE
# =====================================
tab_overview, tab_products, tab_costs, tab_risks = st.tabs([
    "📊 Financial Performance",
    "🍬 Product Diagnostics",
    "💰 Cost & Price Analysis",
    "🧠 Risks & Strategic Insights"
])

# -------------------------------------
# TAB 1: FINANCIAL PERFORMANCE
# -------------------------------------
with tab_overview:
    if df.empty:
        st.warning("⚠️ No data available for the selected filters. Please adjust your criteria.")
    else:
        # Visual Block 1: Revenue vs profit grouped bar
        with st.container(border=True):
            st.markdown('<div class="section-title">📊 Revenue vs. Gross Profit Comparison</div>', unsafe_allow_html=True)
            division_compare = (
                df.groupby('division')[['sales','gross_profit']]
                .sum()
                .reset_index()
                .rename(columns={'sales': 'Revenue', 'gross_profit': 'Gross Profit'})
            )
            
            fig_compare = px.bar(
                division_compare,
                x='division',
                y=['Revenue', 'Gross Profit'],
                barmode='group',
                title='Revenue vs. Gross Profit by Product Division',
                color_discrete_map={
                    'Revenue': '#0D9488',     # Teal
                    'Gross Profit': '#10B981' # Emerald
                },
                labels={'value': 'Value ($)', 'division': 'Division', 'variable': 'Financial Metric'}
            )
            fig_compare = customize_plotly_chart(fig_compare)
            st.plotly_chart(fig_compare, use_container_width=True)
            
        # Visual Block 2: Division Distribution Pies
        with st.container(border=True):
            st.markdown('<div class="section-title">🏢 Division Distribution Shares</div>', unsafe_allow_html=True)
            col_pie1, col_pie2 = st.columns(2)
            
            # Pie Chart: Revenue by Division
            division_revenue = df.groupby('division')['sales'].sum().reset_index().rename(columns={'sales': 'Sales ($)'})
            fig_div_revenue = px.pie(
                division_revenue,
                names='division',
                values='Sales ($)',
                title='Revenue Distribution by Division',
                color_discrete_sequence=['#0D9488', '#2DD4BF', '#F59E0B', '#6366F1']
            )
            fig_div_revenue = customize_plotly_chart(fig_div_revenue)
            fig_div_revenue.update_traces(textposition='inside', textinfo='percent+label')
            
            with col_pie1:
                st.plotly_chart(fig_div_revenue, use_container_width=True)
                
            # Pie Chart: Profit by Division
            division_profit = df.groupby('division')['gross_profit'].sum().reset_index().rename(columns={'gross_profit': 'Gross Profit ($)'})
            fig_div_profit = px.pie(
                division_profit,
                names='division',
                values='Gross Profit ($)',
                title='Profit Distribution by Division',
                color_discrete_sequence=['#10B981', '#34D399', '#F59E0B', '#6366F1']
            )
            fig_div_profit = customize_plotly_chart(fig_div_profit)
            fig_div_profit.update_traces(textposition='inside', textinfo='percent+label')
            
            with col_pie2:
                st.plotly_chart(fig_div_profit, use_container_width=True)
            
        # Visual Block 3: Margin Spread Box Plots
        with st.container(border=True):
            st.markdown('<div class="section-title">📈 Margin Distribution Range</div>', unsafe_allow_html=True)
            # Build a color map that covers every division present in the filtered data
            _division_palette = {
                'Chocolate': '#0D9488',
                'Other': '#F59E0B',
                'Sugar': '#10B981'
            }
            _fallback_colors = ['#6366F1', '#EC4899', '#F97316', '#14B8A6', '#8B5CF6']
            _divisions_in_data = df['division'].unique().tolist()
            _color_map = {}
            _fallback_idx = 0
            for _div in _divisions_in_data:
                if _div in _division_palette:
                    _color_map[_div] = _division_palette[_div]
                else:
                    _color_map[_div] = _fallback_colors[_fallback_idx % len(_fallback_colors)]
                    _fallback_idx += 1

            fig_margin = px.box(
                df,
                x='division',
                y='gross_margin_pct',
                title='Gross Margin Distribution Range by Division',
                color='division',
                color_discrete_map=_color_map,
                labels={'division': 'Division', 'gross_margin_pct': 'Gross Margin %'}
            )
            fig_margin = customize_plotly_chart(fig_margin)
            fig_margin.update_layout(showlegend=False)
            st.plotly_chart(fig_margin, use_container_width=True)

# -------------------------------------
# TAB 2: PRODUCT DIAGNOSTICS
# -------------------------------------
with tab_products:
    if df.empty:
        st.warning("⚠️ No data available for the selected filters. Please adjust your criteria.")
    else:
        # Visual Block 1: Horizontal Top Products
        with st.container(border=True):
            st.markdown('<div class="section-title">🍬 Top Performing Products</div>', unsafe_allow_html=True)
            col_prod1, col_prod2 = st.columns(2)
            
            # Horizontal Bar: Top Revenue Products
            top_rev = (
                df.groupby('product_name')['sales']
                .sum()
                .sort_values(ascending=False)
                .head(show_top_n)
                .reset_index()
                .rename(columns={'sales': 'Sales ($)', 'product_name': 'Product Name'})
            )
            
            fig_rev = px.bar(
                top_rev,
                x='Sales ($)',
                y='Product Name',
                orientation='h',
                title=f'Top {show_top_n} Products by Sales Revenue',
                color_discrete_sequence=['#0D9488']
            )
            fig_rev = customize_plotly_chart(fig_rev)
            fig_rev.update_layout(yaxis=dict(autorange="reversed"))
            
            with col_prod1:
                st.plotly_chart(fig_rev, use_container_width=True)
                
            # Horizontal Bar: Top Profit Products
            top_prof = (
                df.groupby('product_name')['gross_profit']
                .sum()
                .sort_values(ascending=False)
                .head(show_top_n)
                .reset_index()
                .rename(columns={'gross_profit': 'Gross Profit ($)', 'product_name': 'Product Name'})
            )
            
            fig_prof = px.bar(
                top_prof,
                x='Gross Profit ($)',
                y='Product Name',
                orientation='h',
                title=f'Top {show_top_n} Products by Gross Profit Contribution',
                color_discrete_sequence=['#10B981']
            )
            fig_prof = customize_plotly_chart(fig_prof)
            fig_prof.update_layout(yaxis=dict(autorange="reversed"))
            
            with col_prod2:
                st.plotly_chart(fig_prof, use_container_width=True)
            
        # Visual Block 2: Margin Leaderboard
        with st.container(border=True):
            st.markdown('<div class="section-title">🏆 Product Margin Leaderboard</div>', unsafe_allow_html=True)
            margin_ld = (
                df.groupby(['product_name', 'division'])['gross_margin_pct']
                .mean()
                .sort_values(ascending=False)
                .reset_index()
                .rename(columns={
                    'product_name': 'Product Name',
                    'division': 'Division',
                    'gross_margin_pct': 'Avg Margin %'
                })
            )
            margin_ld['Avg Margin %'] = margin_ld['Avg Margin %'].round(2)
            
            st.dataframe(
                margin_ld.head(10),
                use_container_width=True,
                hide_index=True
            )
        
        # Visual Block 3: Ledger Audit Trail
        with st.container(border=True):
            st.markdown('<div class="section-title">🔍 Granular Sales Audit Ledger</div>', unsafe_allow_html=True)
            st.dataframe(
                df[['order_id', 'order_date', 'customer_id', 'division', 'product_name', 'sales', 'units', 'gross_profit', 'gross_margin_pct']]
                .rename(columns={
                    'order_id': 'Order ID',
                    'order_date': 'Order Date',
                    'customer_id': 'Customer ID',
                    'division': 'Division',
                    'product_name': 'Product Name',
                    'sales': 'Sales ($)',
                    'units': 'Units',
                    'gross_profit': 'Profit ($)',
                    'gross_margin_pct': 'Margin %'
                }),
                use_container_width=True,
                hide_index=True
            )

# -------------------------------------
# TAB 3: COST & PRICE ANALYSIS
# -------------------------------------
with tab_costs:
    if df.empty:
        st.warning("⚠️ No data available for the selected filters. Please adjust your criteria.")
    else:
        # Visual Block 1: Cost structure metrics
        with st.container(border=True):
            st.markdown('<div class="section-title">💰 Cost Outlays & Spectrum Analysis</div>', unsafe_allow_html=True)
            col_cost1, col_cost2 = st.columns(2)
            
            # Horizontal Bar: Top Cost Products
            top_cost = (
                df.groupby('product_name')['cost']
                .sum()
                .sort_values(ascending=False)
                .head(show_top_n)
                .reset_index()
                .rename(columns={'cost': 'Total Cost ($)', 'product_name': 'Product Name'})
            )
            
            fig_cost = px.bar(
                top_cost,
                x='Total Cost ($)',
                y='Product Name',
                orientation='h',
                title=f'Top {show_top_n} Products by Total Cost Outlays',
                color_discrete_sequence=['#F59E0B']
            )
            fig_cost = customize_plotly_chart(fig_cost)
            fig_cost.update_layout(yaxis=dict(autorange="reversed"))
            
            with col_cost1:
                st.plotly_chart(fig_cost, use_container_width=True)
                
            # Cost Distribution Histogram
            fig_hist = px.histogram(
                df,
                x='cost',
                nbins=30,
                title='Unit Cost Distribution (Frequency Spectrum)',
                color_discrete_sequence=['#0D9488']
            )
            fig_hist = customize_plotly_chart(fig_hist)
            fig_hist.update_layout(
                xaxis_title="Cost Value ($)",
                yaxis_title="Count of Orders"
            )
            
            with col_cost2:
                st.plotly_chart(fig_hist, use_container_width=True)
            
        # Visual Block 2: Scatter plot analysis
        with st.container(border=True):
            st.markdown('<div class="section-title">🔍 Cost vs. Sales Correlation Diagnostics</div>', unsafe_allow_html=True)
            fig_scatter = px.scatter(
                df,
                x='cost',
                y='sales',
                color='division',
                hover_name='product_name',

                color_discrete_map={
                    'Chocolate': '#0D9488',
                    'Other': '#F59E0B',
                    'Sugar': '#10B981'
                },
                labels={'cost': 'Transaction Cost ($)', 'sales': 'Sales Revenue ($)', 'division': 'Division'}
            )
            fig_scatter = customize_plotly_chart(fig_scatter)
            st.plotly_chart(fig_scatter, use_container_width=True)

# -------------------------------------
# TAB 4: RISKS & STRATEGIC INSIGHTS
# -------------------------------------
with tab_risks:
    if df.empty:
        st.warning("⚠️ No data available for the selected filters. Please adjust your criteria.")
    else:
        # Calculate Pareto Revenue Concentration
        top5_revenue = (
            df.groupby('product_name')['sales']
            .sum()
            .sort_values(ascending=False)
            .head(5)
            .sum()
        )
        total_sales_val = df['sales'].sum()
        dependency_pct = (top5_revenue / total_sales_val * 100) if total_sales_val > 0 else 0.0
        
        # Visual Block 1: Revenue Concentration & Audit
        with st.container(border=True):
            st.markdown('<div class="section-title">📊 Revenue Concentration & Audit Controls</div>', unsafe_allow_html=True)
            col_risk1, col_risk2 = st.columns([2, 1])
            
            with col_risk1:
                # Pareto Dual Axis Chart
                pareto_data = (
                    df.groupby('product_name')['sales']
                    .sum()
                    .sort_values(ascending=False)
                    .reset_index()
                )
                
                pareto_data['cumulative_pct'] = (
                    pareto_data['sales'].cumsum() / pareto_data['sales'].sum()
                ) * 100
                
                fig_pareto = go.Figure()
                
                fig_pareto.add_trace(
                    go.Bar(
                        x=pareto_data['product_name'],
                        y=pareto_data['sales'],
                        name='Sales Revenue ($)',
                        marker_color='#0D9488',
                        yaxis='y1'
                    )
                )
                
                fig_pareto.add_trace(
                    go.Scatter(
                        x=pareto_data['product_name'],
                        y=pareto_data['cumulative_pct'],
                        name='Cumulative Sales %',
                        line=dict(color='#F59E0B', width=3),
                        marker=dict(size=6),
                        yaxis='y2'
                    )
                )
                
                fig_pareto.update_layout(
                    title='Product Revenue Contribution concentration (Pareto Curve)',
                    xaxis=dict(title='Product Name', tickangle=45),
                    yaxis=dict(
                        title=dict(text='Sales Revenue ($)', font=dict(color='#0D9488')),
                        tickfont=dict(color='#0D9488')
                    ),
                    yaxis2=dict(
                        title=dict(text='Cumulative Sales %', font=dict(color='#F59E0B')),
                        tickfont=dict(color='#F59E0B'),
                        overlaying='y',
                        side='right',
                        range=[0, 105]
                    ),
                    legend=dict(x=0.05, y=0.95),
                    height=500
                )
                fig_pareto = customize_plotly_chart(fig_pareto)
                st.plotly_chart(fig_pareto, use_container_width=True)
                
            with col_risk2:
                st.markdown("#### 🚨 Concentration Metrics")
                
                # Metric Card inside the Tab (styled amber for warning, theme-aware)
                risk_card_bg = "rgba(245, 158, 11, 0.15)" if DARK else "rgba(254, 252, 232, 0.9)"
                risk_card_header_color = "#FBBF24" if DARK else "#D97706"
                st.markdown(f"""
                <div class="kpi-card" style="border-left: 5px solid {PALETTE['accent_amber']}; background: {risk_card_bg};">
                    <div class="kpi-header" style="color:{risk_card_header_color};">Top 5 Revenue Dependency</div>
                    <div class="kpi-val" style="color:{PALETTE['heading_color']};">{dependency_pct:.2f}%</div>
                </div>
                """, unsafe_allow_html=True)
                
                st.info("A value above 50% indicates that the business is highly dependent on a narrow slice of its inventory (the 80/20 rule). Diversification or contract backing for these products is recommended.")
                
                st.markdown("#### ⚠️ Low Margin Risk Audit (<30%)")
                risk_products = (
                    df[df['gross_margin_pct'] < 30]
                    [['product_name', 'gross_margin_pct']]
                    .drop_duplicates()
                    .rename(columns={'product_name': 'Risk Product', 'gross_margin_pct': 'Margin %'})
                )
                risk_products['Margin %'] = risk_products['Margin %'].round(2)
                
                if not risk_products.empty:
                    st.dataframe(
                        risk_products,
                        use_container_width=True,
                        hide_index=True,
                        height=200
                    )
                else:
                    st.success("✅ No low-margin products detected in selection!")
                
        # Visual Block 2: Executive Strategic Insights
        with st.container(border=True):
            st.markdown('<div class="section-title">🧠 Executive Strategic Insights</div>', unsafe_allow_html=True)
            
            insights = [
                {
                    "title": "🍏 Division Dominance",
                    "text": "The <strong>Chocolate Division</strong> continues to dominate both top-line revenue and gross profit metrics. Expanding premium chocolate product lines presents the highest margin growth potential."
                },
                {
                    "title": "🎯 Sales Concentration Risk",
                    "text": f"The top 5 flagship products account for <strong>{dependency_pct:.1f}%</strong> of total sales. The business remains highly vulnerable to supply chain disruptions or market changes affecting these top sellers."
                },
                {
                    "title": "⚠️ Margin Outliers",
                    "text": "Some products are operating under 30% gross margin. Pricing adjustments or cost negotiations are recommended immediately to prevent profit leakage."
                },
                {
                    "title": "🔍 Lickable Wallpaper Cost Inefficiency",
                    "text": "Lickable Wallpaper remains a major cost outlier relative to sales. Process optimization or material substitutions are required to lower production costs."
                },
                {
                    "title": "🏆 Everlasting Gobstopper Cost Efficiency",
                    "text": "Everlasting Gobstopper demonstrates outstanding cost efficiency and strong pricing power. It represents an ideal candidate for increased marketing spend."
                }
            ]

            col_ins1, col_ins2 = st.columns(2)
            for idx, ins in enumerate(insights):
                target_col = col_ins1 if idx % 2 == 0 else col_ins2
                with target_col:
                    st.markdown(f"""
                    <div class="insight-box">
                        <div class="insight-title">{ins['title']}</div>
                        <div class="insight-text">{ins['text']}</div>
                    </div>
                    """, unsafe_allow_html=True)
