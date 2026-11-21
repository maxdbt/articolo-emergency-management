import re,sys,html,glob,os
sys.stdout.reconfigure(encoding='utf-8')
for f in sys.argv[1:]:
    t=open(f,encoding='utf-8',errors='replace').read()
    s=re.sub(r'<script.*?</script>|<style.*?</style>',' ',t,flags=re.S)
    s=re.sub(r'<[^>]+>',' ',s); s=html.unescape(re.sub(r'\s+',' ',s))
    a=s.find('Descrizione'); b=s.find('Quanto sono chiare')
    body=s[a:b]
    print('==',os.path.basename(f),len(body))
    for m in re.finditer(r'(?i)disabil|fragil|non autosufficien|sord|ciech',body):
        print('   ',body[max(0,m.start()-150):m.end()+150])
