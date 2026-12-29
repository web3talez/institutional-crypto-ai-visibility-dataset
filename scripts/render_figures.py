"""Optional figure renderer. Requires Pillow; core validation/reproduction does not."""
from pathlib import Path
import json, textwrap
from PIL import Image,ImageDraw,ImageFont
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'visualisations'
PAPER='#F2F0EB';INK='#151214';PURPLE='#2412B8';PINK='#ED6A8C';MUTED='#625B6D'
def font(size,bold=False):
    for name in ['/System/Library/Fonts/Helvetica.ttc','DejaVuSans.ttf']:
        try:return ImageFont.truetype(name,size,index=1 if bold and name.endswith('.ttc') else 0)
        except OSError:pass
    return ImageFont.load_default()
logo=Image.open(OUT/'web3talez-logo.png').convert('RGB')
def canvas(title,subtitle):
    im=Image.new('RGB',(1600,1050),PAPER);d=ImageDraw.Draw(im)
    d.text((80,45),'WEB3TALEZ / OPEN RESEARCH',font=font(24,True),fill=PURPLE)
    d.text((80,110),title,font=font(43,True),fill=INK)
    for i,line in enumerate(textwrap.wrap(subtitle,108)):d.text((80,175+i*30),line,font=font(25),fill=MUTED)
    mark=logo.copy();mark.thumbnail((75,75));im.paste(mark,(1445,40))
    d.line((80,900,1520,900),fill='#D8D4DF',width=2)
    d.text((80,925),'Historical observations: 8 October 2026 · Dataset v1.0.0',font=font(23,True),fill=INK)
    d.text((80,962),'Counts are descriptive. Different eligible denominators are shown; no causal or safety ranking.',font=font(21),fill=MUTED)
    d.text((80,995),'Web3talez · scripts/reproduce_findings.py · see docs/methodology.md',font=font(20),fill=MUTED)
    return im,d
def bars(name,title,subtitle,labels,values,value_labels,maxv=None):
    im,d=canvas(title,subtitle);left=470;right=1440;top=285;bottom=850;maximum=maxv or max(values)*1.10
    for i in range(5):
        tick=maximum*i/4;x=left+(right-left)*i/4;d.line((x,top,x,bottom),fill='#D8D4DF',width=1);d.text((x-12,bottom+12),f'{tick:g}',font=font(20),fill=MUTED)
    step=(bottom-top)/len(labels)
    for i,(label,value,text) in enumerate(zip(labels,values,value_labels)):
        y=top+i*step+7;d.text((80,y+5),label,font=font(24),fill=INK);end=left+(right-left)*value/maximum
        d.rounded_rectangle((left,y,end,y+step*.61),radius=6,fill=PURPLE);d.text((end+13,y+3),text,font=font(23,True),fill=INK)
    im.save(OUT/name)
rates=json.loads((ROOT/'data/processed/tested_company_rates.json').read_text());overall=sorted([r for r in rates if r['engine']=='Overall'],key=lambda r:-r['recommendation_rate'])
bars('figure1_eligible_recommendations.png','Eligible recommendation rates','Eight focal companies · first complete answers · denominators differ by confirmed product relevance',[r['company'] for r in overall],[r['recommendation_rate']*100 for r in overall],[f"{r['recommendation_numerator']}/{r['eligible_observations']} ({100*r['recommendation_rate']:.1f}%)" for r in overall],100)
bars('figure2_first_choice_counts.png','Recommended does not mean first choice','First-choice counts within each company’s eligible primary answers',[r['company'] for r in overall],[r['first_choice_numerator'] for r in overall],[str(r['first_choice_numerator']) for r in overall],32)
sens=json.loads((ROOT/'data/processed/branded_prompt_sensitivity.json').read_text())
bars('figure3_branded_sensitivity.png','Removing Fireblocks-branded prompts','Three prompts removed from both engines · eligibility-adjusted Fireblocks recommendations',['All eligible answers','Unbranded eligible answers'],[r['recommendation_rate']*100 for r in sens],[f"{r['recommendations']}/{r['eligible_answers']} ({100*r['recommendation_rate']:.1f}%)" for r in sens],100)
types=json.loads((ROOT/'data/processed/gemini_citation_page_types.json').read_text())
labels={'Learning center or educational article':'Educational','Regulatory or compliance page':'Regulatory / compliance','Comparison page':'Comparison','Product page':'Product','Pricing page':'Pricing','Research report':'Research'}
bars('figure4_gemini_page_types.png','What Gemini’s exact-URL citations linked to','228 citation occurrences from 32 primary answers · repeated links are retained · source labels are not verified claims',[labels.get(r['page_type'],r['page_type']) for r in types],[r['citation_occurrences'] for r in types],[str(r['citation_occurrences']) for r in types],100)
im=Image.new('RGB',(1200,630),PAPER);d=ImageDraw.Draw(im);d.text((65,48),'WEB3TALEZ / OPEN RESEARCH',font=font(22,True),fill=PURPLE)
for y,text in [(130,'INSTITUTIONAL'),(205,'CRYPTO'),(280,'AI VISIBILITY')]:d.text((65,y),text,font=font(62,True),fill=INK)
d.text((68,385),'50 questions · 100 primary AI answers',font=font(26),fill=MUTED);d.text((68,430),'ChatGPT + Gemini · 8 October 2026',font=font(25),fill=MUTED);d.text((68,530),'DATASET v1.0.0',font=font(25,True),fill=PURPLE)
mark=logo.copy();mark.thumbnail((350,350));im.paste(mark,(795,150));im.save(OUT/'repository-cover.png')
print('Rendered four data-backed figures and the branded repository cover.')
