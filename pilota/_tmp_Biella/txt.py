import re,sys,html,glob,os
sys.stdout.reconfigure(encoding='utf-8')
d=sys.argv[1]; n=int(sys.argv[2])
for pat in sys.argv[3:]:
    for f in glob.glob(os.path.join(d,pat)):
        t=open(f,encoding='utf-8',errors='replace').read()
        s=re.sub(r'<script.*?</script>|<style.*?</style>',' ',t,flags=re.S)
        s=re.sub(r'<[^>]+>',' ',s); s=html.unescape(re.sub(r'\s+',' ',s))
        i=s.find('Descrizione'); i=max(i,0)
        print('=====',os.path.basename(f)); print(s[i:i+n]); print()
