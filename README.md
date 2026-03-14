# SEO Optimization Tool

This project is an automated SEO analysis script that evaluates your website's metadata, performs competitor analysis using an LLM, and provides actionable SEO improvement suggestions.

## Features
- **Metadata Extraction**: Crawls your website to extract Titles, Descriptions, and Keywords.
- **Competitor Discovery**: Uses GPT to automatically discover similar websites in your niche.
- **Competitor Analysis**: Crawls your competitors to understand their SEO strategies.
- **Actionable Insights**: Generates SEO suggestions in text, PDF, and Excel formats.
- **Web Interface**: A Flask-based web app for ease of use.

## Setup Instructions

1. **Install Dependencies**:
   Ensure you have Python installed, then install the required packages.
   ```bash
   pip install flask requests beautifulsoup4 openai
   ```
   *(Note: You may also need `reportlab` and `openpyxl` depending on your specific output formats.)*

2. **Set the API Key**:
   The tool requires an OpenRouter API key. Set it as an environment variable before running the script:
   
   **Windows (Command Prompt):**
   ```cmd
   set OPENROUTER_API_KEY=your_api_key_here
   ```
   
   **Windows (PowerShell):**
   ```powershell
   $env:OPENROUTER_API_KEY="your_api_key_here"
   ```

   **Mac/Linux:**
   ```bash
   export OPENROUTER_API_KEY="your_api_key_here"
   ```

## Usage

**Run via Web Interface**
```bash
python app.py
```
Then navigate to `http://127.0.0.1:5000` in your browser.

**Run via Command Line**
```bash
python main.py
```
Follow the interactive prompts to enter your URL and website description.
