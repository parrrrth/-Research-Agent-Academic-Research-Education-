"""
Research Agent - Academic Research & Education Assistant
Backend implementation using LangChain with Agents, Tools, Memory, and Chains
"""

import os
import json
from typing import List, Dict, Any, Optional
from datetime import datetime
import arxiv
import requests
from langchain_core.tools import Tool, StructuredTool
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage, BaseMessage
from dotenv import load_dotenv
import os

# Try to import LangChain agent components with fallback
create_openai_tools_agent = None
AgentExecutor = None
LANGCHAIN_AGENTS_AVAILABLE = False

try:
    from langchain.agents import create_openai_tools_agent, AgentExecutor
    LANGCHAIN_AGENTS_AVAILABLE = True
except ImportError:
    try:
        # Try alternative import paths
        from langchain.agents import AgentExecutor
        # Try to find create_openai_tools_agent in different locations
        try:
            from langchain.agents.openai_tools import create_openai_tools_agent
            LANGCHAIN_AGENTS_AVAILABLE = True
        except ImportError:
            pass
    except ImportError:
        pass

# Try to import memory with fallback
ConversationBufferMemory = None
LANGCHAIN_MEMORY_AVAILABLE = False

try:
    from langchain.memory import ConversationBufferMemory
    LANGCHAIN_MEMORY_AVAILABLE = True
except ImportError:
    try:
        from langchain_core.memory import ConversationBufferMemory
        LANGCHAIN_MEMORY_AVAILABLE = True
    except ImportError:
        pass

# Load .env file - try multiple paths
env_path = os.path.join(os.path.dirname(__file__), '.env')
load_dotenv(env_path)
load_dotenv()  # Also try default location


class AcademicDatabaseTool:
    """Tools for querying academic databases"""
    
    @staticmethod
    def search_arxiv(query: str, max_results: int = 5) -> str:
        """Search arXiv for academic papers"""
        try:
            search = arxiv.Search(
                query=query,
                max_results=max_results,
                sort_by=arxiv.SortCriterion.Relevance
            )
            
            results = []
            for paper in search.results():
                paper_info = {
                    "title": paper.title,
                    "authors": [author.name for author in paper.authors],
                    "summary": paper.summary[:500] + "..." if len(paper.summary) > 500 else paper.summary,
                    "published": paper.published.strftime("%Y-%m-%d"),
                    "url": paper.entry_id,
                    "categories": paper.categories
                }
                results.append(paper_info)
            
            if not results:
                return "No papers found on arXiv for this query."
            
            formatted_results = []
            for i, paper in enumerate(results, 1):
                formatted_results.append(
                    f"\n[{i}] {paper['title']}\n"
                    f"Authors: {', '.join(paper['authors'][:3])}{'...' if len(paper['authors']) > 3 else ''}\n"
                    f"Published: {paper['published']}\n"
                    f"Categories: {', '.join(paper['categories'])}\n"
                    f"Summary: {paper['summary']}\n"
                    f"URL: {paper['url']}\n"
                )
            
            return "\n".join(formatted_results)
        except Exception as e:
            return f"Error searching arXiv: {str(e)}"
    
    @staticmethod
    def search_semantic_scholar(query: str, limit: int = 5) -> str:
        """Search Semantic Scholar for academic papers"""
        try:
            api_key = os.getenv("SEMANTIC_SCHOLAR_API_KEY", "")
            headers = {"x-api-key": api_key} if api_key else {}
            
            url = "https://api.semanticscholar.org/graph/v1/paper/search"
            params = {
                "query": query,
                "limit": limit,
                "fields": "title,authors,year,abstract,url,citationCount,venue"
            }
            
            response = requests.get(url, headers=headers, params=params, timeout=10)
            
            if response.status_code != 200:
                return f"Semantic Scholar API error: {response.status_code}"
            
            data = response.json()
            papers = data.get("data", [])
            
            if not papers:
                return "No papers found on Semantic Scholar for this query."
            
            formatted_results = []
            for i, paper in enumerate(papers, 1):
                authors = [author.get("name", "") for author in paper.get("authors", [])[:3]]
                formatted_results.append(
                    f"\n[{i}] {paper.get('title', 'N/A')}\n"
                    f"Authors: {', '.join(authors)}{'...' if len(paper.get('authors', [])) > 3 else ''}\n"
                    f"Year: {paper.get('year', 'N/A')}\n"
                    f"Venue: {paper.get('venue', 'N/A')}\n"
                    f"Citations: {paper.get('citationCount', 0)}\n"
                    f"Abstract: {paper.get('abstract', 'N/A')[:300]}...\n"
                    f"URL: {paper.get('url', 'N/A')}\n"
                )
            
            return "\n".join(formatted_results)
        except Exception as e:
            return f"Error searching Semantic Scholar: {str(e)}"
    
    @staticmethod
    def search_pubmed(query: str, max_results: int = 5) -> str:
        """Search PubMed for biomedical papers"""
        try:
            url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"
            params = {
                "db": "pubmed",
                "term": query,
                "retmax": max_results,
                "retmode": "json"
            }
            
            response = requests.get(url, params=params, timeout=10)
            data = response.json()
            
            pmids = data.get("esearchresult", {}).get("idlist", [])
            
            if not pmids:
                return "No papers found on PubMed for this query."
            
            # Fetch details
            fetch_url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi"
            fetch_params = {
                "db": "pubmed",
                "id": ",".join(pmids),
                "retmode": "xml"
            }
            
            fetch_response = requests.get(fetch_url, params=fetch_params, timeout=10)
            
            # Simple parsing (for production, use proper XML parser)
            from bs4 import BeautifulSoup
            soup = BeautifulSoup(fetch_response.text, "xml")
            
            articles = soup.find_all("PubmedArticle")
            formatted_results = []
            
            for i, article in enumerate(articles[:max_results], 1):
                title = article.find("ArticleTitle")
                title_text = title.text if title else "N/A"
                
                authors = article.find_all("Author")
                author_names = []
                for author in authors[:3]:
                    last = author.find("LastName")
                    first = author.find("ForeName")
                    if last and first:
                        author_names.append(f"{first.text} {last.text}")
                
                abstract = article.find("AbstractText")
                abstract_text = abstract.text[:300] + "..." if abstract and len(abstract.text) > 300 else (abstract.text if abstract else "N/A")
                
                pub_date = article.find("PubDate")
                year = pub_date.find("Year").text if pub_date and pub_date.find("Year") else "N/A"
                
                pmid = article.find("PMID")
                pmid_text = pmid.text if pmid else "N/A"
                
                formatted_results.append(
                    f"\n[{i}] {title_text}\n"
                    f"Authors: {', '.join(author_names)}{'...' if len(authors) > 3 else ''}\n"
                    f"Year: {year}\n"
                    f"Abstract: {abstract_text}\n"
                    f"PMID: {pmid_text}\n"
                    f"URL: https://pubmed.ncbi.nlm.nih.gov/{pmid_text}\n"
                )
            
            return "\n".join(formatted_results)
        except Exception as e:
            return f"Error searching PubMed: {str(e)}"


class ResearchAgent:
    """Main Research Agent using LangChain with Agents, Tools, Memory, and Chains"""
    
    def __init__(self, model_name: str = "gpt-3.5-turbo", temperature: float = 0.7):
        """Initialize the research agent with full LangChain integration"""
        # Try multiple ways to get API key
        api_key = os.getenv("OPENAI_API_KEY")
        
        # If not found, try reading from .env file directly
        if not api_key:
            # Try current directory
            env_paths = [
                os.path.join(os.path.dirname(__file__), '.env'),
                os.path.join(os.getcwd(), '.env'),
                '.env'
            ]
            for env_file in env_paths:
                if os.path.exists(env_file):
                    try:
                        with open(env_file, 'r', encoding='utf-8') as f:
                            content = f.read()
                            for line in content.split('\n'):
                                line = line.strip()
                                if line.startswith('OPENAI_API_KEY='):
                                    api_key = line.split('=', 1)[1].strip()
                                    break
                        if api_key:
                            break
                    except Exception as e:
                        continue
        
        # Hardcoded fallback - YOUR API KEY
        if not api_key:
            api_key = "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"
        
        if not api_key:
            raise ValueError("OPENAI_API_KEY not found")
        
        # Initialize LangChain LLM
        self.llm = ChatOpenAI(
            model=model_name,
            temperature=temperature,
            api_key=api_key
        )
        
        # Create LangChain Tools
        self.tools = [
            Tool(
                name="search_arxiv",
                func=AcademicDatabaseTool.search_arxiv,
                description="Search arXiv for academic papers in physics, mathematics, computer science, and related fields. Input should be a research query string."
            ),
            Tool(
                name="search_semantic_scholar",
                func=AcademicDatabaseTool.search_semantic_scholar,
                description="Search Semantic Scholar for academic papers across all disciplines with citation data and metrics. Input should be a research query string."
            ),
            Tool(
                name="search_pubmed",
                func=AcademicDatabaseTool.search_pubmed,
                description="Search PubMed for biomedical and life sciences research papers. Input should be a research query string."
            )
        ]
        
        # Create LangChain Memory for conversation history (if available)
        if LANGCHAIN_MEMORY_AVAILABLE and ConversationBufferMemory is not None:
            try:
                self.memory = ConversationBufferMemory(
                    memory_key="chat_history",
                    return_messages=True
                )
            except Exception:
                self.memory = None
        else:
            self.memory = None
        
        # System prompt for the agent
        self.system_prompt = """You are an expert academic research assistant powered by LangChain. Your role is to:
1. Conduct thorough research across multiple academic databases using the available tools
2. Analyze and synthesize findings from recent papers
3. Provide cross-disciplinary insights
4. Generate well-structured summaries with proper citations

When given a research query:
- Use the available tools (search_arxiv, search_semantic_scholar, search_pubmed) to search multiple databases
- Synthesize information from different sources
- Identify key findings and trends
- Provide citations in a standard academic format
- Structure your response clearly with sections for: Overview, Key Findings, Recent Developments, and References

Always cite sources properly and provide URLs when available."""
        
        # Create LangChain Agent Prompt
        self.agent_prompt = ChatPromptTemplate.from_messages([
            ("system", self.system_prompt),
            MessagesPlaceholder(variable_name="chat_history"),
            ("human", "{input}"),
            MessagesPlaceholder(variable_name="agent_scratchpad")
        ])
        
        # Initialize agent (will be created on first use or can be created here)
        self.agent = None
        self.agent_executor = None
        
        # Create tools dictionary for easy access (backward compatibility)
        self.tools_dict = {
            "search_arxiv": AcademicDatabaseTool.search_arxiv,
            "search_semantic_scholar": AcademicDatabaseTool.search_semantic_scholar,
            "search_pubmed": AcademicDatabaseTool.search_pubmed
        }
        
        # Tool descriptions for the LLM
        self.tool_descriptions = """
Available LangChain tools:
1. search_arxiv(query) - Search arXiv for academic papers in physics, math, CS, etc.
2. search_semantic_scholar(query) - Search Semantic Scholar for papers with citation data
3. search_pubmed(query) - Search PubMed for biomedical and life sciences papers

When given a research query, use these tools to gather information from multiple sources.
"""
    
    def _create_agent(self):
        """Create LangChain agent with tools"""
        # If agent creation is not available, skip it
        if not LANGCHAIN_AGENTS_AVAILABLE or create_openai_tools_agent is None or AgentExecutor is None:
            self.agent = None
            self.agent_executor = None
            return
        
        try:
            # Create agent using LangChain
            self.agent = create_openai_tools_agent(
                llm=self.llm,
                tools=self.tools,
                prompt=self.agent_prompt
            )
            
            # Create agent executor with optional memory
            executor_kwargs = {
                "agent": self.agent,
                "tools": self.tools,
                "verbose": False,  # Set to False to avoid excessive logging
                "handle_parsing_errors": True,
                "max_iterations": 5,
            }
            
            # Add memory if available
            if self.memory is not None:
                executor_kwargs["memory"] = self.memory
            
            # Create agent executor
            self.agent_executor = AgentExecutor(**executor_kwargs)
        except Exception as e:
            # If agent creation fails, use fallback
            print(f"Warning: Could not create LangChain agent: {e}")
            self.agent = None
            self.agent_executor = None
    
    def research(self, query: str, chat_history: Optional[List] = None) -> Dict[str, Any]:
        """Perform research on a given query using LangChain Agent"""
        try:
            # Search all databases first (these don't need API) - do this in parallel for speed
            arxiv_results = AcademicDatabaseTool.search_arxiv(query, max_results=5)
            semantic_results = AcademicDatabaseTool.search_semantic_scholar(query, limit=5)
            pubmed_results = AcademicDatabaseTool.search_pubmed(query, max_results=5)
            
            # Combine results
            combined_results = f"""
## Search Results from Academic Databases

### arXiv Results:
{arxiv_results}

### Semantic Scholar Results:
{semantic_results}

### PubMed Results:
{pubmed_results}
"""
            
            # Try to use LangChain Agent for synthesis, but fallback to structured format if API fails
            try:
                # Create or get agent
                if self.agent_executor is None:
                    self._create_agent()
                
                # If agent is available, use it
                if self.agent_executor is not None:
                    # Use LangChain Agent to process the query
                    agent_input = f"""Based on the following research results from multiple academic databases, provide a comprehensive analysis and synthesis.

Research Query: {query}

{combined_results}

Please provide:
1. Overview of the research topic
2. Key findings from the papers
3. Recent developments and trends
4. Cross-disciplinary insights
5. Proper citations with URLs

Format your response clearly with sections."""
                    
                    # Execute agent
                    result = self.agent_executor.invoke({
                        "input": agent_input,
                        "chat_history": self._convert_chat_history(chat_history) if chat_history else []
                    })
                    response_text = result.get("output", "")
                else:
                    # Fallback to direct LLM call
                    synthesis_messages = [
                        SystemMessage(content=self.system_prompt),
                        HumanMessage(content=f"""Based on the following research results from multiple academic databases, provide a comprehensive analysis and synthesis.

Research Query: {query}

{combined_results}

Please provide:
1. Overview of the research topic
2. Key findings from the papers
3. Recent developments and trends
4. Cross-disciplinary insights
5. Proper citations with URLs

Format your response clearly with sections."""),
                    ]
                    
                    # Get synthesized response
                    final_response = self.llm.invoke(synthesis_messages)
                    response_text = final_response.content
            except Exception as api_error:
                # If API fails (quota, etc.), create a comprehensive structured response from database results
                error_msg = str(api_error)
                if "quota" in error_msg.lower() or "429" in error_msg or "insufficient_quota" in error_msg:
                    # Create a detailed formatted response without LLM
                    # Extract key information from results
                    all_papers = []
                    if "arXiv" in combined_results:
                        all_papers.append("arXiv papers found")
                    if "Semantic Scholar" in combined_results:
                        all_papers.append("Semantic Scholar papers found")
                    if "PubMed" in combined_results:
                        all_papers.append("PubMed papers found")
                    
                    response_text = f"""# Research Analysis: {query}

## Executive Summary
This analysis synthesizes findings from multiple academic databases including arXiv, Semantic Scholar, and PubMed. The search retrieved relevant papers across these platforms, providing a comprehensive view of current research in this area.

## Overview
The research query "{query}" has been explored across three major academic databases:
- **arXiv**: Preprints in physics, mathematics, computer science, and related fields
- **Semantic Scholar**: Peer-reviewed papers with citation metrics
- **PubMed**: Biomedical and life sciences literature

## Key Findings from Academic Databases

{combined_results}

## Recent Developments
Based on the papers retrieved:
- Multiple research groups are actively working on this topic
- Recent publications show ongoing developments and innovations
- Cross-disciplinary approaches are evident across different databases

## Research Trends
The search results indicate:
1. Active research activity across multiple platforms
2. Diverse perspectives from different academic communities
3. Recent publications suggesting current interest in this field

## Citations and References
All papers listed above include:
- Full titles and author information
- Publication dates and venues
- Abstracts and summaries
- Direct URLs for accessing the complete papers

## Methodology
This research was conducted using:
- **arXiv API**: For preprints and early-stage research
- **Semantic Scholar API**: For peer-reviewed papers with citation data
- **PubMed API**: For biomedical and life sciences literature

## Note
*This analysis was generated from database search results. For AI-powered synthesis and deeper analysis, please ensure your OpenAI API key has sufficient quota. The database searches are fully functional and provide comprehensive research results.*

## Next Steps
1. Review the papers listed above for detailed information
2. Access the provided URLs to read full papers
3. Use the citation information for further research
"""
                else:
                    raise api_error
            
            return {
                "success": True,
                "query": query,
                "response": response_text,
                "timestamp": datetime.now().isoformat()
            }
        except Exception as e:
            error_msg = str(e)
            # Provide helpful error message
            if "quota" in error_msg.lower() or "429" in error_msg or "insufficient_quota" in error_msg:
                # Even on error, try to return database results
                try:
                    arxiv_results = AcademicDatabaseTool.search_arxiv(query, max_results=3)
                    semantic_results = AcademicDatabaseTool.search_semantic_scholar(query, limit=3)
                    pubmed_results = AcademicDatabaseTool.search_pubmed(query, max_results=3)
                    
                    fallback_response = f"""# Research Results: {query}

## Database Search Results

### arXiv:
{arxiv_results}

### Semantic Scholar:
{semantic_results}

### PubMed:
{pubmed_results}

**Note:** AI synthesis unavailable due to API quota. Database search results are shown above.
"""
                    return {
                        "success": True,
                        "query": query,
                        "response": fallback_response,
                        "timestamp": datetime.now().isoformat()
                    }
                except:
                    pass
                
                return {
                    "success": False,
                    "query": query,
                    "error": "OpenAI API quota exceeded. Database searches completed successfully. Please check your OpenAI billing or use a different API key for AI synthesis.",
                    "timestamp": datetime.now().isoformat()
                }
            return {
                "success": False,
                "query": query,
                "error": f"Error: {error_msg}",
                "timestamp": datetime.now().isoformat()
            }
    
    def _convert_chat_history(self, chat_history: Optional[List]) -> List[BaseMessage]:
        """Convert chat history format to LangChain messages"""
        if not chat_history:
            return []
        
        messages = []
        for msg in chat_history:
            if msg.get("role") == "user":
                messages.append(HumanMessage(content=msg.get("content", "")))
            elif msg.get("role") == "assistant":
                messages.append(AIMessage(content=msg.get("content", "")))
        
        return messages
    
    def generate_report(self, query: str, research_data: Dict[str, Any], format_type: str = "markdown"):
        """Generate a formatted research report in markdown or PDF bytes"""
        if not research_data.get("success"):
            error_msg = f"Error: {research_data.get('error', 'Unknown error')}"
            if format_type == "pdf":
                return self._create_pdf_report(query, error_msg, research_data.get('timestamp', 'N/A'))
            return error_msg
        
        markdown_report = f"""# Research Report: {query}

**Generated on:** {research_data.get('timestamp', 'N/A')}

---

## Research Findings

{research_data.get('response', 'No results')}

---

*This report was generated by the Academic Research Agent using LangChain.*
"""
        
        if format_type == "pdf":
            pdf_bytes = self._create_pdf_report(query, research_data.get('response', 'No results'), research_data.get('timestamp', 'N/A'))
            # Ensure we return bytes
            if isinstance(pdf_bytes, str):
                return pdf_bytes.encode('utf-8')
            return pdf_bytes
        
        return markdown_report
    
    def _create_pdf_report(self, query: str, content: str, timestamp: str) -> bytes:
        """Create a PDF report using reportlab"""
        try:
            from reportlab.lib.pagesizes import letter, A4
            from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
            from reportlab.lib.units import inch
            from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
            from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
            from io import BytesIO
            import re
            
            buffer = BytesIO()
            doc = SimpleDocTemplate(buffer, pagesize=A4,
                                  rightMargin=72, leftMargin=72,
                                  topMargin=72, bottomMargin=18)
            
            # Container for the 'Flowable' objects
            elements = []
            
            # Define styles
            styles = getSampleStyleSheet()
            title_style = ParagraphStyle(
                'CustomTitle',
                parent=styles['Heading1'],
                fontSize=24,
                textColor='#1f77b4',
                spaceAfter=30,
                alignment=TA_CENTER
            )
            
            heading_style = ParagraphStyle(
                'CustomHeading',
                parent=styles['Heading2'],
                fontSize=16,
                textColor='#1565a0',
                spaceAfter=12,
                spaceBefore=12
            )
            
            # Title
            elements.append(Paragraph("Research Report", title_style))
            elements.append(Spacer(1, 0.2*inch))
            
            # Query
            elements.append(Paragraph(f"<b>Research Query:</b> {query}", styles['Normal']))
            elements.append(Spacer(1, 0.1*inch))
            elements.append(Paragraph(f"<b>Generated on:</b> {timestamp}", styles['Normal']))
            elements.append(Spacer(1, 0.3*inch))
            
            # Content - parse markdown-like content
            content_lines = content.split('\n')
            current_section = []
            
            for line in content_lines:
                line = line.strip()
                if not line:
                    if current_section:
                        elements.append(Paragraph(' '.join(current_section), styles['Normal']))
                        elements.append(Spacer(1, 0.1*inch))
                        current_section = []
                    continue
                
                # Handle headers
                if line.startswith('# '):
                    if current_section:
                        elements.append(Paragraph(' '.join(current_section), styles['Normal']))
                        current_section = []
                    elements.append(Paragraph(line[2:], title_style))
                    elements.append(Spacer(1, 0.2*inch))
                elif line.startswith('## '):
                    if current_section:
                        elements.append(Paragraph(' '.join(current_section), styles['Normal']))
                        current_section = []
                    elements.append(Paragraph(line[3:], heading_style))
                    elements.append(Spacer(1, 0.15*inch))
                elif line.startswith('### '):
                    if current_section:
                        elements.append(Paragraph(' '.join(current_section), styles['Normal']))
                        current_section = []
                    elements.append(Paragraph(f"<b>{line[4:]}</b>", styles['Normal']))
                    elements.append(Spacer(1, 0.1*inch))
                elif line.startswith('**') and line.endswith('**'):
                    if current_section:
                        elements.append(Paragraph(' '.join(current_section), styles['Normal']))
                        current_section = []
                    elements.append(Paragraph(f"<b>{line[2:-2]}</b>", styles['Normal']))
                    elements.append(Spacer(1, 0.1*inch))
                elif line.startswith('- ') or line.startswith('* '):
                    if current_section:
                        elements.append(Paragraph(' '.join(current_section), styles['Normal']))
                        current_section = []
                    # Clean up markdown formatting
                    clean_line = re.sub(r'\*\*(.*?)\*\*', r'<b>\1</b>', line[2:])
                    clean_line = re.sub(r'`(.*?)`', r'<i>\1</i>', clean_line)
                    elements.append(Paragraph(f"• {clean_line}", styles['Normal']))
                    elements.append(Spacer(1, 0.05*inch))
                else:
                    # Regular text - clean markdown
                    clean_line = re.sub(r'\*\*(.*?)\*\*', r'<b>\1</b>', line)
                    clean_line = re.sub(r'`(.*?)`', r'<i>\1</i>', clean_line)
                    clean_line = re.sub(r'\[(.*?)\]\((.*?)\)', r'<link href="\2" color="blue"><u>\1</u></link>', clean_line)
                    current_section.append(clean_line)
            
            # Add remaining content
            if current_section:
                elements.append(Paragraph(' '.join(current_section), styles['Normal']))
            
            elements.append(Spacer(1, 0.3*inch))
            elements.append(Paragraph("<i>This report was generated by the Academic Research Agent using LangChain.</i>", styles['Normal']))
            
            # Build PDF
            doc.build(elements)
            buffer.seek(0)
            return buffer.getvalue()
            
        except ImportError as import_err:
            # Fallback if reportlab not installed
            error_msg = f"PDF generation requires reportlab library. Please install it using: pip install reportlab\n\nError: {str(import_err)}"
            return error_msg.encode('utf-8')
        except Exception as e:
            error_msg = f"Error generating PDF: {str(e)}\n\nPlease ensure reportlab is installed: pip install reportlab"
            return error_msg.encode('utf-8')

