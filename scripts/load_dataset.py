"""Offline example: load the 100 primary answers and eight focal overall rates."""
from pathlib import Path
import csv,json
ROOT=Path(__file__).resolve().parents[1]
with (ROOT/'data/processed/primary_responses.csv').open(encoding='utf-8',newline='') as f:answers=list(csv.DictReader(f))
rates=json.loads((ROOT/'data/processed/tested_company_rates.json').read_text())
print('Primary answers:',len(answers))
for row in rates:
    if row['engine']=='Overall':print(row['company'],str(row['recommendation_numerator'])+'/'+str(row['eligible_observations']))
