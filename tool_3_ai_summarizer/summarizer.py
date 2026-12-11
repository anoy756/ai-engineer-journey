import sys

from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel

load_dotenv()
client = OpenAI()

class ReportSummary(BaseModel):
    summary : str
    key_points : list[str]
    numbers_mentioned : list[str]
    recommended_actions : list[str]

MAX_CHARS = 8000   
filename = sys.argv[1] if len(sys.argv) > 1 else "sample_report.txt"
try:
    with open(filename , "r" , encoding = "utf-8") as file:
        text = file.read()
        if not text.strip():
            print("Error : The file is empty. Nothing to summarize")
            sys.exit(1)
        if len(text) > MAX_CHARS:
            print(f"Note : File was too long. Trimmed to first {MAX_CHARS} characters.")
            text = text[:MAX_CHARS]
except FileNotFoundError:
    print(f"Error: File '{filename}' not found.")
    sys.exit(1)

try:
    response = client.chat.completions.parse(
        model="gpt-4o-mini", 
        messages=[
            {"role": "system", "content": "Extract structured data from the report."},
            {"role": "user", "content": f'Report:\n"""\n{text}\n""""'}
        ],
        response_format=ReportSummary,
    )
    '''
    open ai make this json and send it to OpenAI server 
    {
    "model": "gpt-4o-mini",
    "messages": [
    {
      "role": "system",
      "content": "Extract structured data from the report."
    },
    {
      "role": "user",
      "content": "Report:\n\"\"\"\nQ4 Operations & Sales Review — Meeting Notes...\n\"\"\""
    }
  ]
}
    '''
    
except Exception as e:  # noqa: BLE001
    print(f"API Error : {e}")
    sys.exit(1)

result = response.choices[0].message.parsed
if result:
    json_text = result.model_dump_json(indent = 2)
    print(json_text)
    with open("summary_output.json" , "w" , encoding="utf-8") as f:
        f.write(json_text)
        print("Saved output to summary_output.json")
if response.usage:
    token_usage = response.usage.total_tokens
    print(f"The total number of token used : {token_usage}")
    