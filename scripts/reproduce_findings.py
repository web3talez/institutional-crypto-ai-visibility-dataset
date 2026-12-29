"""Reproduce historical Web3talez findings with Python's standard library only."""
import argparse, csv, json, collections, datetime, math
from pathlib import Path
from urllib.parse import urldefrag

def read(path):
    with path.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))

def dump_table(out,name,rows):
    out.mkdir(parents=True,exist_ok=True)
    if rows:
        with (out/(name+'.csv')).open('w',encoding='utf-8',newline='') as f:
            w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    (out/(name+'.json')).write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

def calculate(root):
    raw=read(root/'data/raw/raw_responses.csv');queries=read(root/'data/raw/queries.csv')
    labels=read(root/'data/raw/query_level_results.csv');citations=read(root/'data/raw/citation_source_analysis.csv')
    matrix=read(root/'data/source_summaries/company_category_matrix.csv');summary=read(root/'data/source_summaries/company_visibility_summary.csv')
    primary={}
    for r in sorted(raw,key=lambda r:datetime.datetime.fromisoformat(r['timestamp_end'].replace('Z','+00:00'))):
        if r['status']=='complete':primary.setdefault((r['query_id'],r['engine']),r)
    key=lambda r:(r['query_id'],r['engine'],r['run_number'])
    keys={key(r) for r in primary.values()};praw=[r for r in raw if key(r) in keys]
    ql=[r for r in labels if key(r) in keys];pc=[r for r in citations if key(r) in keys]
    exact=[r for r in pc if r['url_status']=='exact' and r['url'].strip()]
    confirmed={(r['company'],r['category']) for r in matrix if r['product_presence']=='confirmed'}
    focal=sorted({r['company'] for r in matrix});commercial={'buyer_intent','pricing','comparison','alternatives'}
    def eligible(r):
        category=r['category']
        if category=='Commercial comparison and buyer intent':category={'Q047':'Custody','Q048':'Custody','Q049':'Stablecoin infrastructure'}.get(r['query_id'])
        return any(c==r['company'] for c,_ in confirmed) if category is None else (r['company'],category) in confirmed
    def count(rows,field):return sum(r[field]=='True' for r in rows)
    def rate(n,d):return n/d if d else ''
    metrics=[]
    for company in focal:
        for engine in ['ChatGPT','Gemini','Overall']:
            allrows=[r for r in ql if r['company']==company and (engine=='Overall' or r['engine']==engine)]
            erows=[r for r in allrows if eligible(r)];cr=[r for r in erows if r['intent_type'] in commercial];den=len(erows)
            result={'company':company,'engine':engine,'eligible_observations':den}
            for field,prefix in [('mentioned','mention'),('recommended','recommendation'),('first_choice','first_choice'),('supported_by_visible_citation','citation'),('owned_citation','owned_citation')]:
                result[prefix+'_numerator']=count(erows,field);result[prefix+'_rate']=rate(result[prefix+'_numerator'],den)
            result.update(all_query_mentions=count(allrows,'mentioned'),all_query_recommendations=count(allrows,'recommended'),commercial_recommendation_numerator=count(cr,'recommended'),commercial_eligible_denominator=len(cr),commercial_recommendation_rate=rate(count(cr,'recommended'),len(cr)),confirmed_product_categories=sum(c==company for c,_ in confirmed),confirmed_categories_with_recommendation=len({r['category'] for r in allrows if r['recommended']=='True' and (company,r['category']) in confirmed}),query_groups_with_recommendation=len({r['category'] for r in allrows if r['recommended']=='True'}))
            if engine=='Overall':
                by=collections.defaultdict(set)
                for r in allrows:
                    if r['mentioned']=='True':by[r['query_id']].add(r['engine'])
                result['cross_engine_both_numerator']=sum(len(v)==2 for v in by.values());result['matched_query_denominator']=50;result['cross_engine_visibility_share']=result['cross_engine_both_numerator']/50
            else:result.update(cross_engine_both_numerator='',matched_query_denominator='',cross_engine_visibility_share='')
            metrics.append(result)
    recon=[]
    for new in metrics:
        old=next(r for r in summary if r['company']==new['company'] and r['engine']==new['engine'])
        for field,actual in new.items():
            if field not in old or field in {'company','engine'} or actual=='':continue
            try:
                decimals=len(old[field].partition('.')[2]) if ('rate' in field or field=='cross_engine_visibility_share') else None
                match=math.isclose(float(old[field]),round(float(actual),decimals) if decimals is not None else float(actual),rel_tol=1e-9,abs_tol=1e-9)
            except ValueError:match=str(old[field])==str(actual)
            recon.append({'company':new['company'],'engine':new['engine'],'field':field,'source_value':old[field],'recomputed_value':actual,'matches':match})
    leaders=[]
    for category in sorted({r['category'] for r in ql}):
        counts=collections.Counter(r['company'] for r in ql if r['category']==category and r['recommended']=='True')
        for co,n in sorted(counts.items(),key=lambda p:(-p[1],p[0])):
            leaders.append({'category':category,'company':co,'recommendation_answers':n,'answer_denominator':10,'is_category_leader':n==max(counts.values())})
    domains=[]
    for domain in sorted({r['domain'] for r in exact}):
        rows=[r for r in exact if r['domain']==domain]
        domains.append({'domain':domain,'citation_occurrences':len(rows),'distinct_base_urls':len({urldefrag(r['url'])[0] for r in rows}),'distinct_answers':len({key(r) for r in rows})})
    domains.sort(key=lambda r:(-r['citation_occurrences'],r['domain']))
    unique_pages={}
    for r in exact:unique_pages.setdefault(urldefrag(r['url'])[0],r)
    page_inventory=[]
    for url,first_row in unique_pages.items():
        rows=[r for r in exact if urldefrag(r['url'])[0]==url]
        page_inventory.append({'base_url':url,'first_occurrence_page_type':first_row['page_type'],'all_occurrence_page_types':json.dumps(sorted({r['page_type'] for r in rows})),'citation_occurrences':len(rows),'distinct_answers':len({key(r) for r in rows}),'classification_conflict':len({r['page_type'] for r in rows})>1})
    unique_types=[{'page_type':typ,'unique_pages_first_occurrence_label':n,'unique_page_denominator':len(unique_pages)} for typ,n in sorted(collections.Counter(r['page_type'] for r in unique_pages.values()).items(),key=lambda p:(-p[1],p[0]))]
    types=[]
    for page_type in sorted({r['page_type'] for r in exact}):
        rows=[r for r in exact if r['page_type']==page_type]
        types.append({'page_type':page_type,'citation_occurrences':len(rows),'citation_denominator':len(exact),'distinct_base_urls_with_this_occurrence_label':len({urldefrag(r['url'])[0] for r in rows}),'share':len(rows)/len(exact)})
    types.sort(key=lambda r:(-r['citation_occurrences'],r['page_type']))
    first=[]
    for engine in ['ChatGPT','Gemini']:
        for co,n in sorted(collections.Counter(r['company'] for r in ql if r['engine']==engine and r['first_choice']=='True').items(),key=lambda p:(-p[1],p[0])):
            first.append({'engine':engine,'company':co,'first_choice_answers':n,'all_answer_denominator':50})
    branded={r['query_id'] for r in queries if 'fireblocks' in r['query'].lower()}
    fire=[r for r in ql if r['company']=='Fireblocks' and eligible(r)]
    sensitivity=[]
    for label,rows in [('all_eligible',fire),('unbranded_eligible',[r for r in fire if r['query_id'] not in branded])]:
        sensitivity.append({'scope':label,'company':'Fireblocks','eligible_answers':len(rows),'recommendations':count(rows,'recommended'),'first_choices':count(rows,'first_choice'),'recommendation_rate':rate(count(rows,'recommended'),len(rows))})
    intent=[]
    for label in ['commercial','discovery','commercial_unbranded']:
        rows=[r for r in ql if r['company']=='Fireblocks' and ((r['intent_type'] in commercial) if label!='discovery' else (r['intent_type'] not in commercial)) and (label!='commercial_unbranded' or r['query_id'] not in branded)]
        intent.append({'scope':label,'company':'Fireblocks','answer_denominator':len(rows),'recommendations':count(rows,'recommended'),'first_choices':count(rows,'first_choice'),'recommendation_rate':rate(count(rows,'recommended'),len(rows))})
    custody=[]
    for co in ['Anchorage Digital','Fireblocks','BitGo','Copper']:
        rows=[r for r in ql if r['company']==co and r['query_id'] in {'Q001','Q002','Q003','Q004'}]
        custody.append({'company':co,'answer_denominator':8,'recommendations':count(rows,'recommended'),'first_choices':count(rows,'first_choice')})
    # Match the first later complete observation, independently of attempts/run numbering.
    repeats={}
    for r in sorted(raw,key=lambda r:r['timestamp_end']):
        if r['status']=='complete' and key(r) not in keys:repeats.setdefault((r['query_id'],r['engine']),r)
    lookup={(r['query_id'],r['engine'],r['run_number'],r['company']):r for r in labels};repeat_stats=[]
    for engine in ['ChatGPT','Gemini']:
        pairs=[]
        for (qid,e),r in repeats.items():
            if e==engine:
                for co in focal:pairs.append((lookup[(*key(primary[(qid,e)]),co)],lookup[(*key(r),co)]))
        result={'engine':engine,'matched_queries':len(pairs)//8,'company_query_pair_denominator':len(pairs)}
        for field in ['recommended','first_choice','supported_by_visible_citation']:
            changed=sum(a[field]!=b[field] for a,b in pairs);result[field+'_changed']=changed;result[field+'_change_rate']=rate(changed,len(pairs))
        repeat_stats.append(result)
    owned=[r for r in exact if r['ownership']=='owned']
    counts={'frozen_queries':len(queries),'categories':len({r['category'] for r in queries}),'raw_attempts':len(raw),'failed_or_incomplete':sum(r['status']!='complete' for r in raw),'complete_attempts':sum(r['status']=='complete' for r in raw),'primary_answers':len(praw),'complete_repeats':len(repeats),'primary_company_rows':len(ql),'primary_citation_records':len(pc),'primary_exact_gemini_citations':len(exact),'primary_gemini_answers_with_exact_urls':len({key(r) for r in exact}),'distinct_exact_base_urls':len({urldefrag(r['url'])[0] for r in exact}),'owned_association_citation_records':len(owned),'owned_association_distinct_base_urls':len({urldefrag(r['url'])[0] for r in owned}),'chatgpt_first_choice_answers':sum(r['engine']=='ChatGPT' and r['first_choice']=='True' for r in ql),'gemini_first_choice_answers':sum(r['engine']=='Gemini' and r['first_choice']=='True' for r in ql),'summary_compared_cells':len(recon),'summary_mismatches':sum(not r['matches'] for r in recon)}
    tables={'primary_responses':praw,'primary_recommendations':ql,'primary_citations':pc,'gemini_exact_citations':exact,'tested_company_rates':metrics,'category_recommendations':leaders,'gemini_citation_domains':domains,'gemini_citation_page_types':types,'gemini_unique_pages':page_inventory,'gemini_unique_page_types':unique_types,'first_choices_by_engine':first,'branded_prompt_sensitivity':sensitivity,'fireblocks_intent_comparison':intent,'unbranded_custody_comparison':custody,'repeat_stability':repeat_stats,'source_summary_reconciliation':recon}
    return counts,tables

def main():
    p=argparse.ArgumentParser();p.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1]);p.add_argument('--output',type=Path);args=p.parse_args();counts,tables=calculate(args.root)
    if args.output:
        for name,rows in tables.items():dump_table(args.output,name,rows)
        (args.output/'reproduction.json').write_text(json.dumps(counts,indent=2)+'\n')
    print(json.dumps(counts,indent=2))
if __name__=='__main__':main()
