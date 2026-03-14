import requests
import json
import pandas as pd
from fpdf import FPDF
import os
import re

def generate_seo_suggestions(config, description):
    print("\n🧠 Generating SEO suggestions using GPT...")

    # Load existing site metadata
    with open("your_site_metadata.txt", "r", encoding="utf-8") as f:
        your_metadata = f.read()
    with open("competitor_metadata.txt", "r", encoding="utf-8") as f:
        competitor_metadata = f.read()

    # Construct prompt
    prompt = f"""
You are an SEO expert. Based on the following competitor metadata:

{competitor_metadata}

Now, improve the metadata for the pages below:

{your_metadata}

Please return SEO-optimized:
- Meta Title (max 60 chars)
- Meta Description (max 160 chars)
- Keywords (comma-separated)

Output format:
**URL:** ...
**Title:** ...
**Description:** ...
**Keywords:** ...
"""

    # Send to OpenRouter API
    headers = {
        "Authorization": f"Bearer {config['openrouter_api_key']}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": config["model"],
        "messages": [
            {"role": "system", "content": "You are an expert SEO assistant."},
            {"role": "user", "content": prompt}
        ]
    }

    response = requests.post("https://openrouter.ai/api/v1/chat/completions", headers=headers, data=json.dumps(payload))

    if response.status_code == 200:
        content = response.json()["choices"][0]["message"]["content"]

        # Save as TXT
        with open("seo_suggestions.txt", "w", encoding="utf-8") as f:
            f.write(content)

        # ✅ Markdown-aware parser
        pattern = re.compile(
            r'\*\*URL:\*\*\s*(.*?)\s*\*\*Title:\*\*\s*(.*?)\s*\*\*Description:\*\*\s*(.*?)\s*\*\*Keywords:\*\*\s*(.*?)(?=\n\*\*URL:|\Z)',
            re.DOTALL
        )

        matches = pattern.findall(content)

        data = []
        for match in matches:
            url, title, description, keywords = [item.strip() for item in match]
            data.append({
                "URL": url,
                "Title": title,
                "Description": description,
                "Keywords": keywords
            })

        if not data:
            print("⚠️ No entries parsed from GPT response. Please verify formatting.")
            return

        # Save as XLSX and PDF in same folder
        base_path = os.path.dirname(os.path.abspath(__file__))
        excel_path = os.path.join(base_path, "seo_suggestions.xlsx")
        pdf_path = os.path.join(base_path, "seo_suggestions.pdf")

        # Save Excel
        df = pd.DataFrame(data)
        df.to_excel(excel_path, index=False)

        # Save PDF
        pdf = FPDF()
        pdf.add_page()
        pdf.set_auto_page_break(auto=True, margin=15)
        pdf.set_font("Arial", size=10)

        for row in data:
            pdf.set_font("Arial", "B", 10)
            pdf.cell(0, 10, f"URL: {row['URL']}", ln=True)
            pdf.set_font("Arial", "", 10)
            pdf.multi_cell(0, 8, f"Title: {row['Title']}\nDescription: {row['Description']}\nKeywords: {row['Keywords']}\n")
            pdf.ln(2)

        pdf.output(pdf_path)

        print("\n✅ Suggestions saved as:")
        print(f"   📄 seo_suggestions.txt")
        print(f"   📊 seo_suggestions.xlsx")
        print(f"   📘 seo_suggestions.pdf")

    else:
        print(f"❌ LLM error: {response.status_code}")
        print(response.text)
