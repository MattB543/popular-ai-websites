# AI URL & Domain Analysis Dashboard

Interactive Streamlit dashboard for analyzing URLs mentioned in EA Forum AI-tagged posts, LessWrong posts/comments, and Twitter/X discussions.

## Features

- **Interactive Tables**: Browse and filter domains and URLs with real-time search
- **KPI Metrics**: View key statistics at a glance
- **Multi-source Analysis**: Combines data from EA Forum, LessWrong, and Twitter
- **Scoring System**: Weighted scoring based on post/comment quality and source

## Local Development

### Prerequisites

- Python 3.8+
- pip

### Installation

1. Clone this repository or navigate to this folder

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the app:
```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

## Deployment to Streamlit Cloud

### Step 1: Prepare Repository

1. Create a new GitHub repository (e.g., `ai-urls-dashboard`)
2. Copy all files from this folder to your repository
3. Commit and push:

```bash
git init
git add .
git commit -m "Initial commit: AI URLs dashboard"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/ai-urls-dashboard.git
git push -u origin main
```

### Step 2: Deploy on Streamlit Cloud

1. Go to [share.streamlit.io](https://share.streamlit.io)
2. Sign in with your GitHub account
3. Click "New app"
4. Select your repository: `YOUR_USERNAME/ai-urls-dashboard`
5. Set the main file path: `app.py`
6. Click "Deploy"

Your app will be live at: `https://YOUR_USERNAME-ai-urls-dashboard-app-xxxxx.streamlit.app`

### Step 3: (Optional) Custom Domain

In Streamlit Cloud settings, you can configure a custom domain for your app.

## Data Files

The app requires three data files (included):

- `ai_posts_domains.csv` - Domain statistics
- `ai_posts_urls.csv` - URL statistics
- `ai_posts_summary.json` - Summary metadata

## Scoring Methodology

Each URL is scored based on weighted mentions:

- **EA Forum/LessWrong Posts**: 2 points per mention (+1 bonus if post score > 60)
- **EA Forum/LessWrong Comments**: 1 point per mention (+1 bonus if comment score > 20)
- **Twitter/X**: 1 point per mention

Only unique URL mentions per post/comment are counted.

## Project Structure

```
ai_urls_streamlit/
├── app.py                      # Main Streamlit application
├── requirements.txt            # Python dependencies
├── README.md                   # This file
├── .streamlit/
│   └── config.toml            # Streamlit configuration
├── ai_posts_domains.csv       # Domain data
├── ai_posts_urls.csv          # URL data
└── ai_posts_summary.json      # Summary statistics
```

## Updating Data

To update the dashboard with new data:

1. Replace the three CSV/JSON files with updated versions
2. Commit and push to GitHub
3. Streamlit Cloud will automatically redeploy

## License

This dashboard analyzes publicly available data from EA Forum, LessWrong, and Twitter.

## Links

- [EA Forum](https://forum.effectivealtruism.org)
- [LessWrong](https://lesswrong.com)
- [Streamlit Documentation](https://docs.streamlit.io)
