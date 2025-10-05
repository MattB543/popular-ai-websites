"""
AI URL & Domain Analysis Dashboard
Streamlit app for analyzing URLs from EA Forum, LessWrong, and Twitter
"""

import streamlit as st
import pandas as pd
import json
from datetime import datetime

# Configure pandas to allow more cells in styled dataframes
pd.set_option("styler.render.max_elements", 1000000)

# Page config
st.set_page_config(
    page_title="AI URL & Domain Analysis",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS for better styling
st.markdown("""
<style>
    /* Limit container width to 1100px */
    .block-container {
        max-width: 1400px !important;
        padding-left: 2rem;
        padding-right: 2rem;
        width: 95%;
        margin: 0 auto;
    }

    .main > div {
        padding-top: 2rem;
    }
    .stMetric {
        background-color: #f8fafc;
        padding: 1rem;
        border-radius: 0.5rem;
        border: 2px solid #222;
    }
    .stMetric label {
        color: #222 !important;
        font-weight: 600 !important;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        font-size: 0.75rem !important;
    }
    .stMetric [data-testid="stMetricValue"] {
        font-size: 1.75rem !important;
        font-weight: 700 !important;
        color: #222 !important;
    }
    .scoring-info {
        background-color: #f8fafc;
        border-left: 4px solid #222;
        padding: 1rem 1.25rem;
        border-radius: 0.375rem;
        margin: 1.25rem 0;
    }
    h1 {
        font-size: 1.875rem !important;
        font-weight: 700 !important;
        margin-bottom: 0.5rem !important;
    }
    h3 {
        font-size: 1.125rem !important;
        font-weight: 600 !important;
        margin-bottom: 0.75rem !important;
    }
    .subtitle {
        color: #666;
        margin-bottom: 1.5rem;
        line-height: 1.5;
    }
    /* Style search input fields */
    input[type="text"] {
        border: 1.5px solid #d1d5db !important;
        border-radius: 6px !important;
        padding: 0.5rem !important;
    }
    input[type="text"]:focus {
        border: 1.5px solid #222 !important;
        outline: none !important;
        box-shadow: 0 0 0 1px #222 !important;
    }
</style>
""", unsafe_allow_html=True)

# Load data
@st.cache_data
def load_data():
    # Load domains
    domains_df = pd.read_csv('ai_posts_domains.csv')
    domains_df.columns = ['Domain', 'EA Forum', 'LessWrong', 'Twitter', 'Total Score']

    # Load URLs
    urls_df = pd.read_csv('ai_posts_urls.csv')
    urls_df.columns = ['URL', 'EA Forum', 'LessWrong', 'Twitter', 'Total Score']

    # Load summary
    with open('ai_posts_summary.json', 'r') as f:
        summary = json.load(f)

    return domains_df, urls_df, summary

# Load all data
domains_df, urls_df, summary = load_data()

# Header
st.title("📊 AI URL & Domain Analysis")
st.markdown(f"""
<div class="subtitle">
Analysis of all URLs found in EA Forum posts tagged with AI-related topics, LessWrong posts, their comments,
and <strong>Twitter/X mentions</strong> from AI safety discussions.
<br><em>Last updated: {datetime.now().strftime('%B %d, %Y at %I:%M %p')}</em>
</div>
""", unsafe_allow_html=True)

# Scoring methodology
st.markdown("""
<div class="scoring-info">
<h3>Scoring Methodology</h3>
<p>Each URL is scored based on weighted mentions across three sources:</p>
<ul>
    <li><strong>EA Forum/LessWrong Posts:</strong> 2 points per mention (+1 bonus if post score > 60)</li>
    <li><strong>EA Forum/LessWrong Comments:</strong> 1 point per mention (+1 bonus if comment score > 20)</li>
    <li><strong>Twitter/X:</strong> 1 point per mention</li>
</ul>
<p style="margin: 8px 0 0;">Only unique URL mentions per post/comment are counted. The <code>Total Score</code> column combines all three sources.</p>
</div>
""", unsafe_allow_html=True)

# KPIs in columns
st.markdown("### Key Metrics")
col1, col2, col3, col4, col5, col6 = st.columns(6)

with col1:
    st.metric("Posts Analyzed", f"{summary['posts_processed']:,}")

with col2:
    st.metric("Comments Analyzed", f"{summary['comments_processed']:,}")

with col3:
    st.metric("Twitter Mentions", f"{summary.get('twitter_total_mentions', 0):,}")

with col4:
    total_mentions = summary['total_url_mentions'] + summary.get('twitter_total_mentions', 0)
    st.metric("Total URL Mentions", f"{total_mentions:,}")

with col5:
    st.metric("Unique URLs", f"{summary['unique_urls']:,}")

with col6:
    st.metric("Unique Domains", f"{summary['unique_domains']:,}")

st.markdown("---")

# Tabs for domains and URLs
tab1, tab2 = st.tabs(["🌐 Top Domains", "🔗 All URLs"])

with tab1:
    st.markdown("### Top Domains by Total Score")
    st.markdown("*Domains are normalized (www. prefix removed)*")

    # Add search functionality
    search_domain = st.text_input("🔍 Filter domains", "", key="domain_search")

    # Filter dataframe
    filtered_domains = domains_df.copy()
    if search_domain:
        filtered_domains = domains_df[
            domains_df['Domain'].str.contains(search_domain, case=False, na=False)
        ].copy()

    # Add rank column
    filtered_domains.insert(0, 'Rank', range(1, len(filtered_domains) + 1))

    # Apply pandas styling for font size
    styled_domains = filtered_domains.style.set_properties(**{
        'font-size': '16px'
    })

    # Display dataframe with formatting
    st.dataframe(
        styled_domains,
        use_container_width=True,
        hide_index=True,
        height=600,
        column_config={
            "Rank": st.column_config.NumberColumn(
                "Rank",
                width=50,
            ),
            "Domain": st.column_config.TextColumn(
                "Domain",
                width="medium",
            ),
            "EA Forum": st.column_config.NumberColumn(
                "EA Forum",
                format="%d",
                width="small",
            ),
            "LessWrong": st.column_config.NumberColumn(
                "LessWrong",
                format="%d",
                width="small",
            ),
            "Twitter": st.column_config.NumberColumn(
                "Twitter",
                format="%d",
                width="small",
            ),
            "Total Score": st.column_config.NumberColumn(
                "Total Score",
                format="%d",
                width="small",
            ),
        }
    )

    st.caption(f"Showing {len(filtered_domains):,} of {len(domains_df):,} domains")

with tab2:
    st.markdown("### All URLs by Total Score")

    # Add search functionality
    search_url = st.text_input("🔍 Filter URLs", "", key="url_search")

    # Filter dataframe
    filtered_urls = urls_df.copy()
    if search_url:
        filtered_urls = urls_df[
            urls_df['URL'].str.contains(search_url, case=False, na=False)
        ].copy()

    # Add rank column
    filtered_urls.insert(0, 'Rank', range(1, len(filtered_urls) + 1))

    # Apply pandas styling for font size
    styled_urls = filtered_urls.style.set_properties(**{
        'font-size': '16px'
    })

    # Display dataframe with formatting
    st.dataframe(
        styled_urls,
        use_container_width=True,
        hide_index=True,
        height=600,
        column_config={
            "Rank": st.column_config.NumberColumn(
                "Rank",
                width=50,
            ),
            "URL": st.column_config.LinkColumn(
                "URL",
                width="large",
            ),
            "EA Forum": st.column_config.NumberColumn(
                "EA Forum",
                format="%d",
                width="small",
            ),
            "LessWrong": st.column_config.NumberColumn(
                "LessWrong",
                format="%d",
                width="small",
            ),
            "Twitter": st.column_config.NumberColumn(
                "Twitter",
                format="%d",
                width="small",
            ),
            "Total Score": st.column_config.NumberColumn(
                "Total Score",
                format="%d",
                width="small",
            ),
        }
    )

    st.caption(f"Showing {len(filtered_urls):,} of {len(urls_df):,} URLs")

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #6b7280; font-size: 0.875rem;">
Generated from EA Forum AI-tagged posts analysis •
<a href="https://forum.effectivealtruism.org" target="_blank" style="color: #222;">EA Forum</a>
</div>
""", unsafe_allow_html=True)
