# Quick Start Guide

## Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

Or use the setup script:
```bash
python setup.py
```

## Step 2: Configure API Key

1. Create a `.env` file in the project root (or copy from `env_example.txt`)
2. Add your OpenAI API key:
   ```
   OPENAI_API_KEY=sk-your-actual-api-key-here
   ```

You can get an API key from: https://platform.openai.com/api-keys

## Step 3: Run the Application

```bash
streamlit run app.py
```

The application will open in your browser automatically.

## Step 4: Use the Research Agent

1. Enter a research query in the "Research" tab
2. Click "Search" to conduct research
3. View results, check chat history, and download reports

## Example Queries

- "Recent advances in transformer architectures"
- "Machine learning applications in drug discovery"
- "Climate change impact on biodiversity"
- "Quantum computing algorithms"

## Troubleshooting

**Error: OPENAI_API_KEY not found**
- Make sure you created a `.env` file
- Check that the key is correctly formatted (no quotes, no spaces)

**Import errors**
- Run: `pip install -r requirements.txt`
- Make sure you're using Python 3.8+

**Connection errors**
- Check your internet connection
- Some APIs may have rate limits

