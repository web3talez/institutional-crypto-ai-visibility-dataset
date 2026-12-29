"""Validate release mirrors, keys, joins, published figures and checksums offline."""
import sys
sys.dont_write_bytecode=True
import argparse, csv, json, hashlib, collections, tempfile, math
from pathlib import Path
from reproduce_findings import calculate, read

def validate(root,checksums=True):
    results=[]
    def check(name,condition):
        results.append({'check':name,'status':'PASS' if condition else 'FAIL'})
    tables={}
    def scalar(value):return '' if value is None else str(value)
    for path in sorted((root/'data').rglob('*.csv')):
        csvrows=read(path);jsonrows=json.loads(path.with_suffix('.json').read_text())
        canonical=[{k:scalar(v) for k,v in row.items()} for row in jsonrows]
        check('CSV/JSON mirror: '+str(path.relative_to(root)),csvrows==canonical)
        tables[path.stem]=csvrows
    check('31 structured table pairs',len(tables)==31)
    keys={'queries':['query_id'],'raw_responses':['query_id','engine','run_number'],'query_level_results':['query_id','engine','run_number','company'],'citation_source_analysis':['query_id','engine','run_number','citation_index'],'company_visibility_summary':['company','engine'],'company_category_matrix':['company','category'],'commercial_query_gaps':['company','query_id','engine']}
    for name,columns in keys.items():
        rows=tables[name];check('Unique nonmissing key: '+name,len(rows)==len({tuple(r[c] for c in columns) for r in rows}) and all(all(r[c] for c in columns) for r in rows))
    ids={r['query_id'] for r in tables['queries']};check('Frozen Q001-Q050',ids=={'Q'+str(i).zfill(3) for i in range(1,51)})
    for name in ['raw_responses','query_level_results','citation_source_analysis','commercial_query_gaps']:check('Query foreign keys: '+name,all(r['query_id'] in ids for r in tables[name]))
    key=lambda r:(r['query_id'],r['engine'],r['run_number'])
    complete={key(r) for r in tables['raw_responses'] if r['status']=='complete'}
    for name in ['query_level_results','citation_source_analysis']:check('Complete-attempt foreign keys: '+name,all(key(r) in complete for r in tables[name]))
    check('Private conversation URLs omitted',all(not r['conversation_url'] and len(r['conversation_reference_sha256'])==64 for r in tables['raw_responses']))
    counts,derived=calculate(root)
    expected={'frozen_queries':50,'categories':10,'raw_attempts':152,'failed_or_incomplete':34,'complete_attempts':118,'primary_answers':100,'complete_repeats':18,'primary_company_rows':1307,'primary_citation_records':535,'primary_exact_gemini_citations':228,'primary_gemini_answers_with_exact_urls':32,'distinct_exact_base_urls':83,'owned_association_citation_records':26,'owned_association_distinct_base_urls':10,'chatgpt_first_choice_answers':49,'gemini_first_choice_answers':48,'summary_compared_cells':408,'summary_mismatches':0}
    for name,value in expected.items():check('Reproduced count: '+name,counts[name]==value)
    for name,rows in derived.items():check('Fresh deterministic reproduction: '+name,rows==json.loads((root/'data/processed'/(name+'.json')).read_text()))
    pq=derived['primary_recommendations'];pa=derived['primary_responses'];check('50 primary answers per engine',collections.Counter(r['engine'] for r in pa)=={'ChatGPT':50,'Gemini':50})
    check('Five questions per category',set(collections.Counter(r['category'] for r in tables['queries']).values())=={5})
    check('Recommendation implies mention',all(r['mentioned']=='True' for r in pq if r['recommended']=='True'))
    check('First choice implies recommendation',all(r['recommended']=='True' for r in pq if r['first_choice']=='True'))
    check('800 focal-company primary rows',sum(r['tested_company']=='True' for r in pq)==800)
    check('No guessed ChatGPT URLs',all(not r['url'] for r in tables['citation_source_analysis'] if r['engine']=='ChatGPT'))
    check('17 conflicting page-type assignments',sum(r['classification_conflict'] for r in derived['gemini_unique_pages'])==17)
    expected_rates={'Fireblocks':(70,90,23),'Copper':(26,38,1),'Anchorage Digital':(33,70,3),'Chainalysis':(11,24,8),'Alchemy':(9,24,4),'QuickNode':(9,24,1),'Circle':(25,70,4),'Ondo':(4,34,2)}
    for company,(n,den,first) in expected_rates.items():
        row=next(r for r in derived['tested_company_rates'] if r['engine']=='Overall' and r['company']==company)
        check('Published eligible/first-choice figures: '+company,(row['recommendation_numerator'],row['eligible_observations'],row['first_choice_numerator'])==(n,den,first))
    sens=derived['branded_prompt_sensitivity'];check('Fireblocks branded sensitivity 70/90 to 64/84; 23 to 17 first',[(r['recommendations'],r['eligible_answers'],r['first_choices']) for r in sens]==[(70,90,23),(64,84,17)])
    check('Intent comparison 45/56,25/44,39/50',[(r['recommendations'],r['answer_denominator']) for r in derived['fireblocks_intent_comparison']]==[(45,56),(25,44),(39,50)])
    check('Unbranded custody counts 8,7,7,6',[r['recommendations'] for r in derived['unbranded_custody_comparison']]==[8,7,7,6])
    for domain,n in [('openfort.io',18),('alchemy.com',11),('agioratings.io',11),('cobo.com',9),('eco.com',9),('fireblocks.com',2)]:
        check('Published Gemini domain count: '+domain,next(r['citation_occurrences'] for r in derived['gemini_citation_domains'] if r['domain']==domain)==n)
    for typ,n,pages in [('Learning center or educational article',91,34),('Comparison page',32,6),('Regulatory or compliance page',17,10),('Product page',12,4),('Pricing page',10,3),('Documentation',5,3),('Research report',5,4)]:
        check('Page-type occurrences and disjoint page count: '+typ,next(r['citation_occurrences'] for r in derived['gemini_citation_page_types'] if r['page_type']==typ)==n and next(r['unique_pages_first_occurrence_label'] for r in derived['gemini_unique_page_types'] if r['page_type']==typ)==pages)
    first={(r['engine'],r['company']):r['first_choice_answers'] for r in derived['first_choices_by_engine']}
    check('Fireblocks first by engine 16/7',first['ChatGPT','Fireblocks']==16 and first['Gemini','Fireblocks']==7)
    check('Ledger Enterprise first by engine 1/7',first['ChatGPT','Ledger Enterprise']==1 and first['Gemini','Ledger Enterprise']==7)
    check('Bridge first by engine 6/6',first['ChatGPT','Bridge']==first['Gemini','Bridge']==6)
    expected_leaders={'Custody':{'Anchorage Digital':10},'Compliance, AML and blockchain intelligence':{'Chainalysis':10,'Elliptic':10},'Blockchain infrastructure and APIs':{'Alchemy':9,'QuickNode':9},'Crypto payments':{'BVNK':10},'Stablecoin infrastructure':{'Bridge':9},'Tokenization and real-world assets':{'Securitize':7},'Wallet infrastructure':{'Fireblocks':10},'Institutional trading and settlement':{'Fireblocks':9},'Security':{'Fireblocks':9},'Commercial comparison and buyer intent':{'Fireblocks':10}}
    for cat,leaders in expected_leaders.items():check('Published category leader: '+cat,{r['company']:r['recommendation_answers'] for r in derived['category_recommendations'] if r['category']==cat and r['is_category_leader']}==leaders)
    # Supporting publication CSVs must reconcile with the primary labels, including non-focal companies.
    category_map={'Institutional crypto custody':'Custody','Crypto compliance and AML':'Compliance, AML and blockchain intelligence','Crypto payments':'Crypto payments','Stablecoin infrastructure':'Stablecoin infrastructure','Blockchain APIs':'Blockchain infrastructure and APIs','Asset tokenization':'Tokenization and real-world assets','Institutional wallet infrastructure':'Wallet infrastructure','Institutional trading and settlement':'Institutional trading and settlement','Digital asset security':'Security','Commercial comparisons and buyer intent':'Commercial comparison and buyer intent'}
    for row in tables['web3talez_institutional_crypto_categories']:
        companies=row['Companies recommended'].split(', ');freq=row['Frequency'].replace(' each','').split(', ')
        if len(freq)==1:freq*=len(companies)
        check('Supporting category table: '+row['Use case'],all(sum(r['company']==co and r['category']==category_map[row['Use case']] and r['recommended']=='True' for r in pq)==int(n.split('/')[0]) for co,n in zip(companies,freq)))
    repeat=derived['repeat_stability'];check('Published repeat changes',[(r['matched_queries'],r['recommended_changed'],r['first_choice_changed'],r['supported_by_visible_citation_changed']) for r in repeat]==[(10,4,2,8),(8,3,4,4)])
    check('Recovered samples remain partial',len(tables['website_audit_first_pages_sample'])==12 and len(tables['website_audit_first_links_sample'])==12 and len(tables['website_audit_latest_pages_sample'])==6)
    check('First recovered category sum only',sum(int(r['count']) for r in tables['website_audit_first_categories'])==129)
    check('Latest recovered category sum only',sum(int(r['Audited pages']) for r in tables['website_audit_latest_categories'] if r['Category']!='Total')==121)
    for name in ['README.md','LICENSE','CITATION.cff','CHANGELOG.md','CONTRIBUTING.md','dataset_metadata.json','docs/methodology.md','docs/data_dictionary.md','docs/limitations.md','docs/provenance.json','docs/findings.md','docs/discrepancies.md','visualisations/repository-cover.png']:check('Required release file: '+name,(root/name).is_file())
    metadata=json.loads((root/'dataset_metadata.json').read_text());check('Schema.org Dataset metadata',metadata['@type']=='Dataset' and metadata['creator']['name']=='Web3talez' and metadata['version']=='1.0.0')
    check('README contains approved opening',"We wanted to understand how AI assistants recommend companies that provide institutional crypto infrastructure." in (root/'README.md').read_text())
    check('README has no em dash','—' not in (root/'README.md').read_text())
    if checksums:
        for line in (root/'SHA256SUMS').read_text().splitlines():
            digest,name=line.split('  ',1);check('SHA-256: '+name,hashlib.sha256((root/name).read_bytes()).hexdigest()==digest)
    failed=sum(r['status']=='FAIL' for r in results)
    return {'status':'PASS' if not failed else 'FAIL','checks':len(results),'passed':len(results)-failed,'failed':failed,'reproduction_counts':counts,'results':results}

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1]);p.add_argument('--report',type=Path);p.add_argument('--skip-checksums',action='store_true');a=p.parse_args();report=validate(a.root,not a.skip_checksums)
    if a.report:a.report.parent.mkdir(parents=True,exist_ok=True);a.report.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k!='results'},indent=2))
    for r in report['results']:
        if r['status']=='FAIL':print('FAIL:',r['check'])
    raise SystemExit(bool(report['failed']))
