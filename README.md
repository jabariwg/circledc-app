# ♻️ CIRCLE-DC - Consortium Resource Engine

A Streamlit web application for managing circular economy resources in data center operations, focusing on liquid cooling, compute assets, power systems, and storage equipment.

## Features

- **Dashboard**: Overview of action items, compliance risks, and marketplace matches
- **Liquid Cooling (TCS)**: Manage fluids, loops, and manifolds with reuse and purification workflows
- **Compute & Silicon**: Track and resell high-value compute assets
- **Power & Energy**: Handle power systems and energy storage with safety compliance
- **Storage**: Manage storage equipment lifecycle

## Installation

1. Clone this repository:
```bash
git clone <your-repo-url>
cd circle_dc
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Running Locally

Run the Streamlit app:
```bash
streamlit run circledc.py
```

The app will open in your browser at `http://localhost:8501`

## Deployment

### Option 1: Streamlit Community Cloud (Recommended)

1. Push your code to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Sign in with your GitHub account
4. Click "New app"
5. Select your repository and set the main file to `circledc.py`
6. Click "Deploy"

Your app will be live at: `https://your-app-name.streamlit.app`

### Option 2: Other Cloud Platforms

- **Heroku**: Use the Streamlit buildpack
- **AWS/Azure/GCP**: Deploy as a containerized app
- **Railway/Render**: Connect your GitHub repo for automatic deployment

## Project Structure

```
.
├── circledc.py          # Main Streamlit application
├── requirements.txt     # Python dependencies
└── README.md           # This file
```

## Technologies

- **Streamlit**: Web framework
- **Pandas**: Data manipulation
- **Python 3.8+**: Programming language

## License

© 2025 Open Sustainability Standard
