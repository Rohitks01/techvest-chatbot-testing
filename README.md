# 🤖 TechVest Chatbot Testing Interface

A Streamlit-based testing interface for the TechVest Chatbot API. This app allows internal teams to test the chatbot functionality with a user-friendly interface.

## ✨ Features

- 💬 Real-time chat interface with conversation history
- 📊 API response time tracking and statistics
- 🔍 Debug information display (context length, search method)
- 🗑️ Clear conversation and new session controls
- 🎨 TechVest branded UI with gradient colors
- 📱 Responsive design

## 🚀 Quick Start (Local Testing)

### 1. Install Dependencies

```bash
cd Chatbot-Testing-App
pip install -r requirements.txt
```

### 2. Configure API Secrets

Create a secrets file:

```bash
# Copy the example file
cp .streamlit/secrets.toml.example .streamlit/secrets.toml
```

Edit `.streamlit/secrets.toml` and add your API credentials:

```toml
[api]
endpoint = "https://your-function-app.azurewebsites.net/api/chat"
key = "your-api-key-here"
```

### 3. Run the App

```bash
streamlit run src/app.py
```

The app will open in your browser at `http://localhost:8501`

## 🌐 Deploy to Streamlit Cloud (FREE)

### Step 1: Push to GitHub

1. Initialize git (if not already done):
   ```bash
   git init
   git add .
   git commit -m "Initial commit - TechVest chatbot testing app"
   ```

2. Create a new GitHub repository and push:
   ```bash
   git remote add origin https://github.com/YOUR_USERNAME/techvest-chatbot-testing.git
   git branch -M main
   git push -u origin main
   ```

### Step 2: Deploy on Streamlit Cloud

1. Go to [share.streamlit.io](https://share.streamlit.io)
2. Sign in with GitHub
3. Click "New app"
4. Select your repository: `YOUR_USERNAME/techvest-chatbot-testing`
5. Set main file path: `Chatbot-Testing-App/src/app.py`
6. Click "Advanced settings" → "Secrets"
7. Paste your secrets:
   ```toml
   [api]
   endpoint = "https://your-function-app.azurewebsites.net/api/chat"
   key = "your-api-key-here"
   ```
8. Click "Deploy!"

Your app will be live at: `https://YOUR_APP_NAME.streamlit.app`

## 📁 Project Structure

```
Chatbot-Testing-App/
├── src/
│   └── app.py              # Main Streamlit application
├── .streamlit/
│   ├── secrets.toml        # API credentials (not in git)
│   ├── secrets.toml.example # Template for secrets
│   └── config.toml         # Streamlit theme config
├── requirements.txt        # Python dependencies
├── .gitignore             # Git ignore rules
└── README.md              # This file
```

## 🧪 Testing Features

The sidebar includes sample test queries:
- What is TechVest?
- Tell me about investments
- What services do you offer?
- How can I contact you?
- What is your delivery approach?

## 📊 Statistics Tracked

- Total queries sent
- Average API response time
- Context length per response
- Retrieval method used

## 🔒 Security Notes

- API credentials are stored in `secrets.toml` (gitignored)
- For Streamlit Cloud, use the secrets management in dashboard
- Never commit `secrets.toml` to version control

## 🤝 Sharing with Team

**Option 1: Streamlit Cloud (Recommended)**
- Deploy once, share the URL with your team
- Everyone can access without setup
- Updates automatically when you push to GitHub

**Option 2: Local Sharing**
- Run locally: `streamlit run src/app.py`
- Share via local network: Use `--server.address 0.0.0.0`
- Team members access via your IP address

## 📝 Notes

- This is a testing interface only - it calls the production API
- All conversations are temporary (not persisted)
- Each browser session gets a unique session ID
- Clear conversation or start new session anytime

## 🆘 Troubleshooting

**"API credentials not configured"**
- Make sure `.streamlit/secrets.toml` exists and has correct format

**"Connection error"**
- Check API endpoint is accessible
- Verify API key is correct
- Check firewall/network settings

**App not loading**
- Ensure Python 3.8+ is installed
- Verify all requirements are installed: `pip install -r requirements.txt`

---

Built with ❤️ for TechVest internal testing
