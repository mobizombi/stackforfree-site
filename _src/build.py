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
# Factual fixes, 24 Dec 2026: vendor pricing pages read that day. (page slug or '*', old, new). build fails if one no longer matches.
FACTS=[
 ('best-free-convertkit-alternatives','but its free plan limits sending and the paid plans climb with your list','and its free plan is generous: up to 10,000 subscribers with unlimited broadcasts. The cost starts when you need its paid features'),
 ('best-free-convertkit-alternatives','If you want creator friendly email without the cost, these are','If you also want funnels or a course without paying, these are'),
 ('best-free-convertkit-alternatives','that is a bigger free toolkit than Kit&#8217;s free tier','that is a wider free toolkit. If you only need email and your list is over 2,000, stay on Kit: its free plan holds five times as many contacts'),
 ('best-free-kartra-alternatives','starts around $99 a month','starts at $59 a month'),
 ('best-free-kartra-alternatives','replacing a $99 to $199 a month tool with $0','replacing a $59 to $119 a month tool with $0'),
 ('best-free-kartra-alternatives','Kartra starts around $99/month','Kartra has a 14-day trial, then starts at $59/month'),
 ('best-free-kajabi-teachable-alternatives','Kajabi starts around $149/month and Teachable&#8217;s free plan takes a big cut of every sale','Kajabi starts at $179/month and Teachable no longer has a free plan: it starts at $39/month and takes 7.5% of each sale on that plan'),
 ('best-free-kajabi-teachable-alternatives','with no transaction fee surprises like Teachable&#8217;s free plan','and it does not take a transaction fee, while Teachable&#8217;s cheapest plan takes 7.5%'),
 ('best-free-kajabi-teachable-alternatives','<strong>3. Thinkific','<strong>2. Thinkific'),
 ('free-marketing-tools','Kajabi&#8217;s $149 a month','Kajabi&#8217;s $179 a month'),
 ('best-free-clickfunnels-alternatives','ClickFunnels only builds funnels, and charges for it. Systeme.io builds','ClickFunnels bundles email with its funnels, but every plan is paid. Systeme.io builds'),
 ('systeme-io-review','so we tested it. Here is our honest Systeme.io review for 2026','so we went through its pricing page and plan limits. Here is our Systeme.io review for 2026'),
 ('systeme-io-review','<li>Sales funnels and landing pages</li>','<li>3 sales funnels, plus landing pages</li>'),
 ('systeme-io-review','<li>Automation and a simple CRM</li>','<li>1 automation rule and a simple CRM</li>'),
 ('best-free-activecampaign-alternatives','You lose some of ActiveCampaign&#8217;s advanced depth, but','The big limit: the free plan includes only 1 automation rule, so if automation is why you use ActiveCampaign, look at Brevo first. Otherwise'),
 # 25 Dec 2026: vendor pages read that day. Groove closed to new customers; Thinkific is trial only; Leadpages Pro is $29 monthly.
 ('best-free-clickfunnels-alternatives','<strong>2. GrooveFunnels</strong> &#8211; free base plan with funnel building.','<strong>2. MailerLite</strong> - one free landing page plus email for up to 250 subscribers. No multi step funnels.'),
 ('best-free-clickfunnels-alternatives','tiny, simple one-page funnels (very basic, cheap).','up to three free one-page sites. Sign-up forms need a paid plan ($19 a year), so on the free plan it is a page, not a funnel.'),
 ('best-free-kartra-alternatives','<li><strong>2. GrooveFunnels</strong> &#8211; free base plan with funnels and pages.</li>\n',''),
 ('best-free-kartra-alternatives','<strong>3. MailerLite</strong> &#8211; if you mainly need email plus simple pages.','<strong>2. MailerLite</strong> - if you mainly need email plus one simple page. Free up to 250 subscribers.'),
 ('best-free-kajabi-teachable-alternatives','<strong>2. Thinkific (free tier)</strong> &#8211; solid course builder with a limited free plan.</li>\n</ul>','<strong>2. Gumroad</strong> - no monthly fee, but it takes 10% + $0.50 of each sale you bring in. Better for a small digital product than a full course.</li>\n</ul>\n<p>Teachable and Thinkific used to be on this list. Neither has a free plan now.</p>'),
 ('best-free-podia-alternatives','free to start (takes a per sale fee).','no monthly fee (takes 10% + $0.50 of each sale you bring in).'),
 ('best-free-podia-alternatives','<li><strong>3. Thinkific (free tier)</strong> &#8211; solid course builder with a limited free plan.</li>\n',''),
 ('best-free-leadpages-alternatives','starts around $49 a month','starts at $29 a month'),
 ('best-free-leadpages-alternatives','it starts around $49/month','plans start at $29/month'),
 ('best-free-leadpages-alternatives','free landing pages bundled with email.','one free landing page bundled with email.'),
 ('best-free-landing-page-builders','free landing pages bundled with email marketing.','one free landing page bundled with email marketing.'),
 # 26 Dec 2026: vendor pricing pages read that day (Q-186). Canva Free (US$0, 5GB, 1.6M+ templates) and Tally Free (unlimited forms and submissions, fair use) still match the page, no change.
 ('free-marketing-tools','CapCut (free) handles short form video, captions, and effects for Reels, TikTok, and Shorts, no watermark headaches, no subscription.','CapCut&#8217;s free plan gives you free templates and basic editing tools for short form video on Reels, TikTok, and Shorts. Premium templates, AI features and 1 TB of cloud storage come with CapCut Pro.'),
 ('free-marketing-tools','Buffer&#8217;s free plan lets you queue posts across your channels so you are not posting manually every day.','Buffer&#8217;s free plan connects up to 3 channels and keeps up to 10 posts scheduled on each, so you are not posting manually every day.'),
 # 27 Dec 2026: vendor pricing pages read that day (Q-198). ActiveCampaign (no free plan, 14-day trial) still matches, no change.
 ('best-free-mailchimp-alternatives','Mailchimp&#8217;s free plan has gotten more limited every year, so','Mailchimp&#8217;s free plan has gotten more limited every year (it is now 250 contacts and 500 emails a month), so'),
 ('best-free-mailchimp-alternatives','free by send volume: up to 100,000 contacts, 300 emails/day, plus SMS.','free by send volume: up to 100,000 contacts and 300 emails a day. SMS needs paid credits.'),
 ('best-free-getresponse-alternatives','free by send volume, up to 100,000 contacts plus SMS.','free by send volume: up to 100,000 contacts and 300 emails a day. SMS needs paid credits.'),
 ('best-free-getresponse-alternatives','It has a limited free tier.','Yes, a limited one: after the free trial you can keep a free version, but every email carries a GetResponse badge and landing pages are capped at 1,000 visitors a month.'),
 ('best-free-activecampaign-alternatives','simple automations on a generous free plan.','up to 3 simple automations on a free plan for 250 subscribers.'),
]
# meta descriptions that would otherwise carry old prices from the excerpt
# <title> overrides (Q-198, 27 Dec 2026): keep '<title> | Stack For Free' at 60 chars or less. The H1 is unchanged.
TITLES={'free-marketing-tools':'Free Marketing Tools: The Complete $0 Stack'}
DESCS={
 'best-free-kajabi-teachable-alternatives':'Kajabi starts at $179 a month and Teachable no longer has a free plan. The free ways to host and sell a course in 2026, with limits and fees.',
 'best-free-kartra-alternatives':'Kartra has no free plan and starts at $59 a month. The best free Kartra alternatives in 2026 for email, funnels, pages and courses.',
 'best-free-leadpages-alternatives':'Leadpages has no free plan and starts at $29 a month. The best free Leadpages alternatives in 2026, with the free plan limits.',
}
DROP={'best-free-kajabi-teachable-alternatives':r'<li>(?:(?!</li>).)*Teachable \(free tier\).*?</li>|<p>(?:(?!</p>).)*Teachable \(free tier\).*?</p>'}
def facts(slug,c):
    for sl,a,b in FACTS:
        if sl!=slug: continue
        assert a in c,(slug,a)
        c=c.replace(a,b)
    if slug in DROP:
        c,n=re.subn(DROP[slug],'',c,flags=re.S); assert n==1,(slug,n)
    for d in ('\u2013','&#8211;'): c=c.replace(d,'-')
    return c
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
DISC='<p class="disc">This page has affiliate links. If you sign up through one we may earn a commission, at no cost to you.</p>'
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
    if p['slug'] in DESCS: return DESCS[p['slug']]
    e=re.sub('<[^>]+>','',p['excerpt']['rendered']).strip()
    return html.unescape(re.sub(r'\s+',' ',e))[:155] or 'Free alternatives to paid marketing tools, ranked.'
if os.path.exists(OUT):
    for x in os.listdir(OUT):
        if x not in ('_src','.git'): shutil.rmtree(os.path.join(OUT,x)) if os.path.isdir(os.path.join(OUT,x)) else os.remove(os.path.join(OUT,x))
def write(path,doc):
    d=OUT+path; os.makedirs(d,exist_ok=True); open(d+'index.html','w').write(doc)
urls=[]
UPD26={'free-marketing-tools'} # Q-186 vendor recheck, 26 Dec 2026
UPD27={'best-free-mailchimp-alternatives','best-free-getresponse-alternatives','best-free-activecampaign-alternatives'} # Q-198 vendor recheck, 27 Dec 2026
D=lambda u:'2026-11-25' if u in ('/','/about/','/privacy/') else ('2026-12-27' if u.strip('/') in UPD27 else ('2026-12-26' if u.strip('/') in UPD26 else '2026-12-25')) # home/about/privacy unchanged since 25 Nov
ALT=[s for s in pages if s.startswith('best-free-')]
for slug,p in pages.items():
    if slug in ('home','blog'): continue
    title=html.unescape(p['title']['rendered']).replace(' (Ranked & Tested)',' (Ranked)').replace('(Honest Review)','(Review)'); title=re.sub(r'^7 Best','Best',title); body=facts(slug,clean(p['content']['rendered']))
    upd='Updated 27 Dec 2026' if slug in UPD27 else ('Updated 26 Dec 2026' if slug in UPD26 else 'Updated 25 Dec 2026')
    disc=DISC if '/go/' in body else ''
    write(f'/{slug}/',shell(f'{TITLES.get(slug,title)} | Stack For Free',desc_of(p),f'/{slug}/',f'<article class="doc"><p class="kicker">{upd}</p><h1>{html.escape(title)}</h1>{disc}{body}</article>'))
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
open(OUT+'/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>https://stackforfree.com{u}</loc><lastmod>{D(u)}</lastmod></url>\n' for u in urls)+'</urlset>\n')
open(OUT+'/404.html','w').write(shell('Not found | Stack For Free','Page not found.','/404.html','<article class="doc"><h1>That page is not here</h1><p><a href="/">Back to the free alternatives</a></p></article>','noindex'))
print(len(urls),'indexed urls')
