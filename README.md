# RAG Document Loader

A comprehensive collection of document loaders for Retrieval-Augmented Generation (RAG) applications using LangChain. This project demonstrates how to load and process various document formats for use in AI applications.

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Installation](#installation)
- [Usage](#usage)
- [Demo Scripts](#demo-scripts)
- [Requirements](#requirements)
- [Project Structure](#project-structure)
- [Configuration](#configuration)
- [Contributing](#contributing)

## 🌟 Overview

This project provides ready-to-use examples for loading different document types into LangChain for RAG applications. It supports text files, PDFs, CSV files, directory-based loading, and web-based content extraction.

## ✨ Features

- **Text File Loading**: Load plain text documents with custom encoding
- **PDF Processing**: Extract text and metadata from PDF documents
- **CSV Data Loading**: Import structured data from CSV files
- **Directory Loading**: Batch process multiple files from directories
- **Web Content Extraction**: Scrape and load content from web pages
- **AI Integration**: Built-in integration with OpenAI GPT models
- **Metadata Extraction**: Automatic extraction of document metadata

## 🚀 Installation

### Prerequisites

- Python 3.12 or higher
- Anaconda or Miniconda (recommended)
- pip package manager

### Step 1: Clone the Repository

```bash
git clone <your-repository-url>
cd RAG_Document_Loader
```

### Step 2: Create Virtual Environment (Optional)

```bash
# Using conda
conda create -n rag_env python=3.12
conda activate rag_env

# Or using venv
python -m venv .venv
.venv\Scripts\activate  # On Windows
source .venv/bin/activate  # On Linux/Mac
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Additional Required Packages

Some packages need to be installed separately:

```bash
pip install pypdf
pip install langchain-community
pip install langchain-openai
```

## 📖 Usage

### 1. Text Loader Demo

Load and process plain text files:

```python
python text_loader_demo.py
```

**Features:**
- Loads text files with UTF-8 encoding
- Extracts content and metadata
- Displays document information

### 2. PDF Loader Demo

Extract content from PDF documents:

```python
python pdf_loader_demo.py
```

**Features:**
- Loads multi-page PDF documents
- Extracts text from specific pages
- Retrieves PDF metadata (author, creation date, etc.)
- Shows total page count

### 3. CSV Loader Demo

Import structured data from CSV files:

```python
python csv_loader_demo.py
```

**Features:**
- Loads CSV files with custom encoding
- Processes each row as a document
- Extracts row content and metadata

### 4. Directory Loader Demo

Batch process multiple documents from a directory:

```python
python directory_loader_demo.py
```

**Features:**
- Loads all PDFs from a specified directory
- Supports glob patterns for file filtering
- Lazy loading for memory efficiency
- Batch processing capabilities

**Note:** Update the `path` parameter to point to your documents directory:

```python
path = "C:/Users/Dell/Documents/Books"  # Change to your directory
```

### 5. Web-Based Loader Demo

Scrape and process web content:

```python
python webbased_loader_demo.py
```

**Features:**
- Loads content from web URLs
- Integrates with OpenAI GPT models
- Uses prompt templates for content analysis
- Extracts structured information from web pages

**Configuration:**
Create a `.env` file with your OpenAI API key:

```env
OPENAI_API_KEY=your_openai_api_key_here
```

## 📦 Demo Scripts

| Script | Purpose | Input Format |
|--------|---------|--------------|
| `text_loader_demo.py` | Load plain text files | `.txt` |
| `pdf_loader_demo.py` | Load PDF documents | `.pdf` |
| `csv_loader_demo.py` | Load CSV data | `.csv` |
| `directory_loader_demo.py` | Batch load from directory | Multiple `.pdf` |
| `webbased_loader_demo.py` | Scrape web content | URLs |

## 📋 Requirements

### Core Dependencies

```
langchain>=0.3.27
langchain-core>=0.3.79
langchain-community>=0.3.31
langchain-openai>=1.0.1
```

### Document Processing

```
pypdf>=6.1.3
pypdf2>=3.0.1
```

### AI/ML Libraries

```
openai>=1.108.1
transformers>=4.54.0
torch>=2.7.1
sentence-transformers>=5.1.0
scikit-learn>=1.7.1
```

### Utilities

```
python-dotenv>=0.21.0
pydantic>=2.11.7
streamlit>=1.48.0
```

For a complete list, see `requirements.txt`.

## 📁 Project Structure

```
RAG_Document_Loader/
│
├── .env                          # Environment variables (API keys)
├── .venv/                        # Virtual environment
├── requirements.txt              # Python dependencies
├── pyproject.toml               # Project configuration
├── README.md                    # This file
│
├── text_loader_demo.py          # Text file loader example
├── pdf_loader_demo.py           # PDF loader example
├── csv_loader_demo.py           # CSV loader example
├── directory_loader_demo.py     # Directory batch loader example
├── webbased_loader_demo.py      # Web scraper example
├── main.py                      # Main application file
│
├── sample.txt.txt               # Sample text file
├── sample.pdf                   # Sample PDF file
└── sample.csv                   # Sample CSV file
```

## ⚙️ Configuration

### Environment Variables

Create a `.env` file in the project root:

```env
# OpenAI Configuration
OPENAI_API_KEY=your_openai_api_key_here

# Optional: Google Gemini (if using)
GOOGLE_API_KEY=your_google_api_key_here

# Optional: Hugging Face (if using)
HUGGINGFACE_API_KEY=your_huggingface_api_key_here
```

### Custom Paths

Update file paths in the demo scripts as needed:

```python
# In directory_loader_demo.py
loader = DirectoryLoader(
    path = "C:/path/to/your/documents",  # Update this
    glob = "*.pdf",
    loader_cls = PyPDFLoader
)
```

## 🔧 Troubleshooting

### Common Issues

**Issue: `ModuleNotFoundError: No module named 'langchain_community'`**

Solution:
```bash
pip install langchain-community
```

**Issue: `ImportError: pypdf package not found`**

Solution:
```bash
pip install pypdf
```

**Issue: `No module named 'langchain_openai'`**

Solution:
```bash
pip install langchain-openai
```

**Issue: File encoding errors**

Solution: Ensure files use UTF-8 encoding or specify the correct encoding:
```python
loader = TextLoader("file.txt", encoding="utf-8")
```

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👥 Authors

- Your Name - Initial work

## 🙏 Acknowledgments

- LangChain for the excellent document loading framework
- OpenAI for GPT models
- The open-source community for various tools and libraries

## 📞 Support

For issues, questions, or contributions, please open an issue in the GitHub repository.

---

**Note:** Remember to never commit your `.env` file or API keys to version control. Add `.env` to your `.gitignore` file.
