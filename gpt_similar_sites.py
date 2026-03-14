import requests
import json

def get_similar_sites_from_gpt(base_url, description, config):
    prompt = f"""
List 5 websites that are similar to {base_url}. They should be focused on similar topics, such as {description}, and be well-known or respected in the field.
Respond with one URL per line, nothing else.
"""

    headers = {
        "Authorization": f"Bearer {config['openrouter_api_key']}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": config["model"],
        "messages": [
            {"role": "system", "content": "You are an internet research assistant."},
            {"role": "user", "content": prompt}
        ]
    }

    try:
        response = requests.post("https://openrouter.ai/api/v1/chat/completions", headers=headers, data=json.dumps(payload))
        if response.status_code == 200:
            content = response.json()["choices"][0]["message"]["content"]
            urls = [line.strip() for line in content.splitlines() if line.startswith("http")]
            return [base_url] + urls
        else:
            print(f"❌ GPT error: {response.status_code} - {response.text}")
            return [base_url]
    except Exception as e:
        print(f"❌ Exception while querying GPT: {e}")
        return [base_url]
