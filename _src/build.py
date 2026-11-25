import json, re, os, html, shutil
SRC=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.dirname(SRC)
AFF='https://systeme.io/?sa=sa0268937518f63bb04763c9bd79550453f8c01553'
pages={p['slug']:p for p in json.load(open(f'{SRC}/pages.json'))}
posts=json.load(open(f'{SRC}/posts.json'))
# posts -> best matching page (consolidate, no fabricated first-person stories)
POSTMAP={
 'run-online-business-free-tool-stack':'free-marketing-tools',
 'best-free-landing-page-builder-2026':'best-free-landing-page-builders',
 'kajabi-vs-systemeio-2026':'best-free-kajabi-teachable-alternatives',
 'how-to-build-free-sales-funnel-2026':'best-free-clickfunnels-alternatives',
 'best-free-teachable-alternative-2026':'best-free-kajabi-teachable-alternatives',
 'best-free-mailchimp-alternative-2026':'best-free-mailchimp-alternatives',
 'best-free-marketing-tools-2026-replace-your-300-month-stack':'free-marketing-tools',
 'best-free-clickfunnels-alternative-in-2026-no-credit-card-needed':'best-free-clickfunnels-alternatives',
 'systeme-io-review-2026-is-it-really-free-honest-look':'systeme-io-review',
 'blog':'',
}
FIX=[ # verified 25 Nov 2026
 (r'free to 1,000 subscribers','free to 250 subscribers'),
 (r'up to 1,000 subscribers','up to 250 subscribers'),
 (r'1,000 subscribers, 12,000 emails/month','250 subscribers, 2,500 emails/month'),
 (r'Free up to 1,000 subscribers and 12,000 emails/month','Free up to 250 subscribers and 2,500 emails/month'),
 (r'unlimited contacts, 300 emails/day','up to 100,000 contacts, 300 emails/day'),
 (r'unlimited contacts plus SMS','up to 100,000 contacts plus SMS'),
 (r'\$27/month','$17/month'),
 (r'250 subscribers and 12,000 emails/month','250 subscribers and 2,500 emails/month'),
]
def clean(c):
    c=re.sub(r'<!--.*?-->','',c,flags=re.S)
    c=re.sub(r'https?://stackforfree\.com/go/systemeio/?','/go/systemeio/',c)
    c=re.sub(r'https?://stackforfree\.com/','/',c)
    # CTA links: drop inline styles, add class + rel
    c=re.sub(r'<a([^>]*?)href="/go/systemeio/"([^>]*)>',lambda m:'<a href="/go/systemeio/" rel="sponsored nofollow" class="go">',c)
    c=re.sub(r'\s(class|style|id|data-[\w-]+)="[^"]*"','',c.replace('class="go"','data-keep="go"')).replace('rel="sponsored nofollow">','rel="sponsored nofollow" class="go">') if False else c
    c=re.sub(r'\sstyle="[^"]*"','',c)
    c=re.sub(r'\sclass="(?!go")[^"]*"','',c)
    c=re.sub(r'\sid="[^"]*"','',c)
    c=re.sub(r'<p>\s*</p>','',c)
    c=c.replace('—','-').replace('&#8212;','-')
    for a,b in FIX: c=re.sub(a,b,c)
    return c.strip()
CSS=open(f'{SRC}/style.css').read()
def shell(title,desc,path,body,robots='index,follow'):
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}"><meta name="robots" content="{robots}">
<link rel="canonical" href="https://stackforfree.com{path}"><link rel="stylesheet" href="/style.css">
<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}"><meta property="og:url" content="https://stackforfree.com{path}"><meta property="og:type" content="article">
</head><body>
<header class="bar"><div class="wrap"><a class="logo" href="/"><span>$0</span> Stack For Free</a><nav><a href="/free-marketing-tools/">The $0 stack</a><a href="/#alternatives">Free alternatives</a><a href="/systeme-io-review/">Systeme.io review</a></nav></div></header>
<main class="wrap">{body}</main>
<footer class="foot"><div class="wrap"><p><strong>Stack For Free</strong> - free alternatives to paid marketing software. Plan limits checked against each vendor's pricing page; they change, so confirm before you commit.</p><p>Some links are affiliate links. If you sign up through them we may earn a commission at no cost to you. It never changes the ranking.</p><p><a href="/about/">About</a> · <a href="/privacy/">Privacy</a></p></div></footer>
</body></html>'''
def desc_of(p):
    e=re.sub('<[^>]+>','',p['excerpt']['rendered']).strip()
    return html.unescape(re.sub(r'\s+',' ',e))[:155] or 'Free alternatives to paid marketing tools, ranked.'
if os.path.exists(OUT):
    for x in os.listdir(OUT):
        if x not in ('_src','.git'): shutil.rmtree(os.path.join(OUT,x)) if os.path.isdir(os.path.join(OUT,x)) else os.remove(os.path.join(OUT,x))
def write(path,doc):
    d=OUT+path; os.makedirs(d,exist_ok=True); open(d+'index.html','w').write(doc)
urls=[]
ALT=[s for s in pages if s.startswith('best-free-')]
for slug,p in pages.items():
    if slug in ('home','blog'): continue
    title=html.unescape(p['title']['rendered']).replace(' (Ranked & Tested)',' (Ranked)').replace('(Honest Review)','(Review)'); body=clean(p['content']['rendered'])
    upd='Updated 25 Nov 2026'
    write(f'/{slug}/',shell(f'{title} | Stack For Free',desc_of(p),f'/{slug}/',f'<article class="doc"><p class="kicker">{upd}</p><h1>{html.escape(title)}</h1>{body}</article>'))
    urls.append(f'/{slug}/')
# home
cards=''.join(f'<a class="card" href="/{s}/"><span class="tool">{html.escape(html.unescape(pages[s]["title"]["rendered"]).replace("Best Free ","").split(" in 20")[0].split(" Alternatives")[0]).lstrip("0123456789 ")}</span><span class="sub">free alternatives</span></a>' for s in sorted(ALT))
home=f'''<section class="hero"><p class="kicker">Updated 25 Nov 2026</p><h1>The paid tool you are about to buy probably has a free alternative.</h1>
<p class="lead">We rank free alternatives to the marketing software people pay for every month: email, funnels, landing pages and courses. Real free plans only, limits checked, no "free trial" tricks.</p>
<p><a class="go" href="/free-marketing-tools/">See the full $0 stack</a> <a class="ghost" href="/go/systemeio/" rel="sponsored nofollow">Or start with the one free all-in-one</a></p></section>
<section id="alternatives"><h2>Pick the tool you want to replace</h2><div class="grid">{cards}</div></section>
<section class="pick"><h2>Our default pick, and why</h2><p>For most people starting out, <strong>Systeme.io's free plan</strong> covers the most ground: unlimited emails to 2,000 contacts, 3 sales funnels, 1 course, a blog and a custom domain, with no time limit and no card. It replaces several subscriptions at once, which is why it tops most of our lists. If you only need email, other tools may suit you better, and each page says so.</p><p><a class="go" href="/go/systemeio/" rel="sponsored nofollow">Try Systeme.io free</a> <a class="ghost" href="/systeme-io-review/">Read the honest review</a></p></section>'''
write('/',shell('Stack For Free - Free Alternatives to Paid Marketing Tools (2026)','Free alternatives to Mailchimp, ClickFunnels, Kajabi, Teachable, Leadpages and more. Real free plans, limits checked, ranked.','/',home)); urls.insert(0,'/')
write('/about/',shell('About | Stack For Free','What Stack For Free is and how we rank tools.','/about/','<article class="doc"><h1>About Stack For Free</h1><p>Stack For Free ranks free alternatives to paid marketing software. We only list tools with a genuinely free plan (not a trial), and we check each plan\'s limits against the vendor\'s own pricing page when we update a page.</p><p>We earn affiliate commissions from some tools, mainly Systeme.io. It ranks first on most lists because its free plan replaces the most paid tools at once, not because of the commission. Where another tool is the better fit, the page says so.</p><p>Spotted an out-of-date limit? Vendors change free plans often. Tell us and we will fix it.</p></article>')); urls.append('/about/')
write('/privacy/',shell('Privacy | Stack For Free','Privacy policy.','/privacy/','<article class="doc"><h1>Privacy</h1><p>This site does not use accounts, forms or advertising cookies. Affiliate links take you to the vendor\'s site, which has its own privacy policy and may set its own cookies to credit the referral.</p></article>')); urls.append('/privacy/')
# go link
os.makedirs(OUT+'/go/systemeio',exist_ok=True)
open(OUT+'/go/systemeio/index.html','w').write(f'<!doctype html><html><head><meta charset="utf-8"><meta name="robots" content="noindex,nofollow"><meta http-equiv="refresh" content="0;url={AFF}"><title>Systeme.io</title><script>location.replace("{AFF}")</script></head><body><a href="{AFF}" rel="sponsored nofollow">Continue to Systeme.io</a></body></html>')
# old posts + blog -> redirects
for p in posts+[{'slug':'blog'}]:
    tgt='/'+(POSTMAP.get(p['slug'],'') and POSTMAP[p['slug']]+'/' or '')
    os.makedirs(OUT+'/'+p['slug'],exist_ok=True)
    open(OUT+'/'+p['slug']+'/index.html','w').write(f'<!doctype html><html><head><meta charset="utf-8"><link rel="canonical" href="https://stackforfree.com{tgt}"><meta name="robots" content="noindex,follow"><meta http-equiv="refresh" content="0;url={tgt}"><title>Moved</title></head><body><a href="{tgt}">This page moved</a></body></html>')
open(OUT+'/style.css','w').write(CSS)
open(OUT+'/CNAME','w').write('stackforfree.com\n')
open(OUT+'/robots.txt','w').write('User-agent: *\nDisallow: /go/\nSitemap: https://stackforfree.com/sitemap.xml\n')
open(OUT+'/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>https://stackforfree.com{u}</loc><lastmod>2026-11-25</lastmod></url>\n' for u in urls)+'</urlset>\n')
open(OUT+'/404.html','w').write(shell('Not found | Stack For Free','Page not found.','/404.html','<article class="doc"><h1>That page is not here</h1><p><a href="/">Back to the free alternatives</a></p></article>','noindex'))
print(len(urls),'indexed urls')
