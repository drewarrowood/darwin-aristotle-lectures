import re,html,sys
def load(fn):
    t=open(fn,'rb').read().decode('utf-8','ignore')
    s=html.unescape(re.sub(r'<[^>]+>','',t))
    return s
def norm(s):
    s=s.replace('\u2019',"'").replace('\u2018',"'").replace('\u201c','"').replace('\u201d','"').replace('æ','ae').replace('œ','oe')
    return s
def find(fn,q):
    s=load(fn)
    # remove page markers and running heads for matching, keep map
    toks=[];pos=[]
    for m in re.finditer(r'\[page\s*\]?\s*([ivxlcdm\d]+)\]?[^\n]*\n|(\S+)',s,flags=re.I):
        if m.group(1): toks.append(('PAGE',m.group(1)))
        else: toks.append(('W',norm(m.group(2))))
    words=[];pages=[];cur='?'
    for k,v in toks:
        if k=='PAGE': cur=v
        else: words.append(v); pages.append(cur)
    qw=norm(q).split()
    joined=' '.join(words)
    i=joined.find(' '.join(qw))
    if i<0: return None
    widx=joined[:i].count(' ')
    # page marker precedes text of the page; the word's page = last marker before it
    return pages[widx], pages[widx+len(qw)-1]
if __name__=='__main__':
    print(find(sys.argv[1],sys.argv[2]))
