import json,sys,urllib.parse,os,subprocess,time
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
def curl(u,fn=None):
    a=['curl','-s','-m','40','-L','-A','Mozilla/5.0 VideoEditBot']+(['-o',fn] if fn else [])+[u]
    r=subprocess.run(a,capture_output=True); return r.stdout
for q in sys.argv[2:]:
    tag,query=q.split('=',1)
    p={'q':query,'license':'cc0,pdm','page_size':20,'mature':'false'}
    raw=curl('https://api.openverse.org/v1/images/?'+urllib.parse.urlencode(p))
    try: d=json.loads(raw)
    except: print(tag,'ERR',raw[:100]); continue
    n=0
    for r in d.get('results',[]):
        w,h=r.get('width') or 0,r.get('height') or 0
        if w and w<1200 and h<1200: continue
        u=r['url']; host=urllib.parse.urlparse(u).netloc
        if host not in('upload.wikimedia.org','images.pexels.com'): continue
        src=u
        if host=='upload.wikimedia.org' and '/commons/' in u and not u.lower().endswith(('.jpg','.jpeg','.png')): continue
        fn=f'{out}/{tag}_{n}.jpg'; curl(src,fn)
        if os.path.getsize(fn)<20000: os.remove(fn); continue
        print(f'{tag}_{n}\t{w}x{h}\t{r["license"]}\t{r.get("source")}\t{r["title"][:50]}\t{src}',flush=True)
        n+=1
        if n>=6: break
    time.sleep(1)
