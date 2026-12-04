from pydantic import BaseModel
from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()

class Day(BaseModel):
    day: int
    activities: list[str]

class TravelPlan(BaseModel):
    city: str
    days: list[Day]

city = input("Enter city: ")
days = int(input("Enter number of days: "))

if days <= 0:
    print("number of days must be positive")
    exit()

client = OpenAI()
response = client.responses.parse(
    model="gpt-4o-mini",
    input=f"Create a {days}-day travel plan for {city}.",
    text_format=TravelPlan
)

plan = response.output_parsed
print(plan.city)

for day in plan.days:
    print(f"Day {day.day}:")

    for activity in day.activities:
        print(f"- {activity}")
