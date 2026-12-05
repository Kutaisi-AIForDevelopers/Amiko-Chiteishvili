from openai import OpenAI
from pydantic import BaseModel
from dotenv import load_dotenv
from pathlib import Path
import os
import json
load_dotenv()

class Review(BaseModel):
    id: str
    text: str
    source_url: str

class Report(BaseModel):
    topic: str
    report_count: int
    evidence_ids: list[str]
    recommedndation: str

class Analysis(BaseModel):
    reports: list[Report]

instructions = """
You are a customer feedback analyst.
Analyze the provided Duolingo reviews.
Group reviews that describe the same problem.

For each problem:
- Create a short topic.
- Count how many reviews describe it.
- Include the IDs of the supporting reviews.
- Provide a practical recommendation.

Ignore positive reviews when identifying problems.

Do not invent review IDs.
Only use IDs provided in the input.
"""

agent = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

file_path = Path(__file__).parent / "duolingo-reviews.json"

with open(file_path, "r", encoding="utf-8") as file:
    data = json.load(file)


reviews = [Review(**review) for review in data["reviews"]]

response = agent.responses.parse(
    model="gpt-4o-mini",
    instructions= instructions,
    input= str(reviews),
    text_format= Analysis
)

analysis = response.output_parsed

valid_ids = [review.id for review in reviews]

for report in analysis.reports:
    if not all(id in valid_ids for id in report.evidence_ids):
        raise ValueError("Invalid review ID found!")

    if report.report_count != len(report.evidence_ids):
        raise ValueError("Report count does not math evidence IDs!")

print(analysis)

report_data = [report.model_dump() for report in analysis.reports]

report_path = Path(__file__).parent / "report.json"

with open(report_path, "w", encoding="utf-8") as file:
    json.dump(report_data, file, indent=4, ensure_ascii=False)