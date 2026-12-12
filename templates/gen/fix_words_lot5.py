import json,re,sys
RULES={
'nfc':[(['pipe'],['bip']),(['fait','blit'],['faiblit']),(['peux','plus'],['paies','plus']),(['A','chaque'],['À','chaque'])],
'qrcode':[(['ordu'],['tordu']),(['de','petit','carré'],['de','petits','carrés']),(['dans','3'],['dans','trois']),(['noir','et','blanc'],['noirs','et','blancs']),(['dit','Wellman'],['dit','où','elle','mène']),(["'ourir"],["'ouvrir"]),(['abimée'],['abîmée']),(['en','bit'],['en','bits']),(['scanner','le'],['scanné','le']),(['Dis','-lui'],['Dis','-le']),(['d',"'erreur"],['d',"'erreurs"])],
'gps':[(['T',"'ouvre"],['Tu','ouvres']),(['s',"'est",'-il','ou','tué'],['sait','-il','où','tu','es']),(['leur','exacte'],['l',"'heure",'exacte']),(['précis','que'],['précise','que']),(['que','celle','du'],['que','celles','du']),(['n',"'en",'voit','rien','au','satellite'],['n',"'envoie",'rien','aux','satellites']),(['Il','l',"'écoute"],['Il',"écoute"]),(['dix','distances'],['des','distances'])],
'photonuit':[(['s',"'acrit"],['ça','crée']),(['ses','petits'],['ces','petits']),(['bonne','nuit'],['mode','nuit']),(['éclaire','si'],['éclaircit']),(['ajoute'],['ajuste'])],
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
json.dump(w,open(f'{n}/assets/words.json','w'),ensure_ascii=False)
