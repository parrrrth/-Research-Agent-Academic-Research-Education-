# Research Agent - Academic Research & Education Assistant

An AI-powered academic research assistant built with LangChain and Streamlit that performs comprehensive research across multiple academic databases, analyzes papers, and generates well-structured reports with citations.

## Features

- 🔍 **Multi-Database Search**: Query arXiv, Semantic Scholar, and PubMed
- 📊 **Cross-Disciplinary Synthesis**: Combine insights from different fields
- 📝 **Citation-Style Reports**: Generate properly formatted academic reports
- 💬 **Chat Interface**: Interactive conversation with research history
- 📥 **Export Reports**: Download research reports in Markdown format

## Prerequisites

- Python 3.8 or higher
- OpenAI API key (required)
- Semantic Scholar API key (optional, for enhanced features)

## Installation

1. **Clone or navigate to the project directory**

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**:
   - Copy `.env.example` to `.env`
   - Add your OpenAI API key:
     ```
     OPENAI_API_KEY=your_openai_api_key_here
     ```
   - (Optional) Add Semantic Scholar API key:
     ```
     SEMANTIC_SCHOLAR_API_KEY=your_semantic_scholar_key_here
     ```

## Usage

1. **Run the Streamlit application**:
   ```bash
   streamlit run app.py
   ```

2. **Access the application**:
   - The app will open in your default browser at `http://localhost:8501`

3. **Using the Research Agent**:
   - Enter your research query in the Research tab
   - Click "Search" to conduct research across academic databases
   - View results, chat history, and download reports

## Project Structure

```
.
├── app.py                 # Streamlit frontend
├── research_agent.py      # LangChain agent backend
├── requirements.txt       # Python dependencies
├── .env.example          # Environment variables template
└── README.md             # This file
```

## How It Works

1. **Agent Initialization**: The LangChain agent is initialized with tools for searching academic databases
2. **Query Processing**: User queries are processed by the agent
3. **Database Search**: The agent uses tools to search arXiv, Semantic Scholar, and PubMed
4. **Synthesis**: Results are synthesized and analyzed
5. **Report Generation**: Well-structured reports with citations are generated

## Supported Databases

- **arXiv**: Physics, mathematics, computer science, and related fields
- **Semantic Scholar**: Comprehensive academic papers with citation data
- **PubMed**: Biomedical and life sciences literature

## Configuration

In the sidebar, you can:
- Select the OpenAI model (gpt-3.5-turbo, gpt-4, etc.)
- Adjust temperature (creativity level)
- Initialize/reinitialize the agent

## Troubleshooting

- **API Key Error**: Make sure your `.env` file exists and contains a valid `OPENAI_API_KEY`
- **Import Errors**: Ensure all dependencies are installed: `pip install -r requirements.txt`
- **Connection Issues**: Check your internet connection for database API access

## License

This project is open source and available for educational purposes.

## Contributing

Feel free to submit issues, fork the repository, and create pull requests for any improvements.

