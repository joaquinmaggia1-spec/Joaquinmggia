import json,sys,urllib.parse,os,subprocess,time,re
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
def curl(u,fn=None):
    a=['curl','-s','-m','90','-L','-A','VideoEditBot/1.0 (educational project)']+(['-o',fn] if fn else [])+[u]
    return subprocess.run(a,capture_output=True).stdout
for q in sys.argv[2:]:
    tag,query=q.split('=',1)
    p={'action':'query','generator':'search','gsrsearch':query+' filetype:bitmap','gsrnamespace':6,'gsrlimit':30,'prop':'imageinfo','iiprop':'url|size|extmetadata|mime','format':'json'}
    raw=curl('https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode(p))
    try: d=json.loads(raw)
    except: print(tag,'ERR',raw[:80]); time.sleep(10); continue
    pages=sorted(d.get('query',{}).get('pages',{}).values(),key=lambda x:x.get('index',99))
    n=0
    for pg in pages:
        ii=pg['imageinfo'][0]
        lic=re.sub('<[^>]+>','',ii.get('extmetadata',{}).get('LicenseShortName',{}).get('value','?'))
        if not re.search(r'CC0|Public domain|PD',lic,re.I): continue
        if ii['width']<1200 or ii['mime']!='image/jpeg' or ii['size']>25e6: continue
        fn=f'{out}/{tag}_{n}.jpg'; curl(ii['url'],fn)
        if not os.path.exists(fn) or os.path.getsize(fn)<30000: continue
        subprocess.run(['mogrify','-resize','1400x1400>',fn])
        print(f'{tag}_{n}\t{ii["width"]}x{ii["height"]}\t{lic}\t{pg["title"][5:60]}',flush=True)
        n+=1
        if n>=6: break
    time.sleep(12)
