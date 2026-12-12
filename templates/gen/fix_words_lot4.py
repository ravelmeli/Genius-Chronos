import json,re,sys
RULES={
'grippe':[(['voit'],['voie']),(['arre'],['aère']),(['t',"'es"],['tu','es'])],
'cyberattaque':[(['entréter'],['traiter']),(['les','répondre'],['répondre']),(['s',"'atturer"],['saturer']),(['Gardes'],['Garde']),(['celles','-ci'],['celle','-ci']),(['T',"'as"],['Tu','as'])],
'euromillions':[(["'euro",'-million'],["'EuroMillions"]),(['le','Romignon'],['à','l',"'EuroMillions"]),(['Dis','-lui'],['Dis','-le']),(['multiplilé'],['multiplié']),(['quel','autre'],['quelle','autre']),(['les','millions'],['des','millions'])],
'f1':[(['Elle','dévie'],['Elles','dévient']),(['A','grande'],['À','grande'])],
}
def strip(s): return s.rstrip('.,?!')
n=sys.argv[1]; w=json.load(open(f'{n}/assets/words_raw.json'))
for pat,rep in RULES[n]:
    i=0; hit=0
    while i<=len(w)-len(pat):
        if all(strip(w[i+k]['word']).lower()==pat[k].lower() for k in range(len(pat))):
            seg=w[i:i+len(pat)]; tail=seg[-1]['word'][len(strip(seg[-1]['word'])):]
            s,e=seg[0]['start'],seg[-1]['end']; m=len(rep)
            new=[{'word':rep[k]+(tail if k==m-1 else ''),'start':round(s+(e-s)*k/m,2),'end':round(s+(e-s)*(k+1)/m,2)} for k in range(m)]
            w[i:i+len(pat)]=new; i+=m; hit+=1
        else: i+=1
    print(n,pat,'->',rep,hit)
if n=='euromillions' and w[0]['word']=='un': w[0]['word']='Un'
json.dump(w,open(f'{n}/assets/words.json','w'),ensure_ascii=False)
