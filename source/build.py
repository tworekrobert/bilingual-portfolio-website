import re, json, sys, os, base64, glob
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,HERE)
import icons
OUT=os.path.abspath(sys.argv[1]) if len(sys.argv)>1 else os.path.join(HERE,'..','public','site.html')
os.chdir(HERE)
data=open('data_raw.js',encoding='utf8').read()
facts=open('facts_raw.html',encoding='utf8').read()
F=json.load(open('fonts.json'))
css=open('card.css').read()
for k,v in F.items(): css=css.replace('{{F_%s}}'%k.upper(),v)
css=icons.css()+css
sounds={os.path.basename(f)[:-5]:base64.b64encode(open(f,'rb').read()).decode() for f in sorted(glob.glob('sounds/*.flac'))}
js=open('card.js').read().replace('{{DATA}}',data).replace('{{SOUNDS}}',json.dumps(sounds))
html=f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Robert Tworek | AI + .NET Developer</title>
<meta name="description" content="Robert Tworek, AI and .NET developer. A portfolio laid out as a deck of printed cards: projects, background and a plain-text summary.">
<meta property="og:title" content="Robert Tworek | AI + .NET Developer">
<meta property="og:description" content="A portfolio laid out as a deck of printed cards: projects, background and a plain-text summary.">
<meta property="og:type" content="website">
<meta property="og:image" content="https://portfoliotworekrobert.vercel.app/og-image.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#b4501f">
<script>window.va=window.va||function(){{(window.vaq=window.vaq||[]).push(arguments);}};</script>
<script defer src="/_vercel/insights/script.js"></script>
<style>
{css}
</style>
</head>
<body>
<a class="skip" href="#facts" data-k="aria_skip">Skip to a plain text view</a>
<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false">
 <filter id="duo" color-interpolation-filters="sRGB"><feColorMatrix type="saturate" values="0"/><feComponentTransfer><feFuncR type="table" tableValues=".227 .957"/><feFuncG type="table" tableValues=".122 .918"/><feFuncB type="table" tableValues=".059 .847"/></feComponentTransfer></filter>
 <filter id="duo-w" color-interpolation-filters="sRGB"><feColorMatrix type="saturate" values="0"/><feComponentTransfer><feFuncR type="table" tableValues="0.169 0.965"/><feFuncG type="table" tableValues="0.071 0.902"/><feFuncB type="table" tableValues="0.094 0.863"/></feComponentTransfer></filter><filter id="duo-u" color-interpolation-filters="sRGB"><feColorMatrix type="saturate" values="0"/><feComponentTransfer><feFuncR type="table" tableValues="0.137 0.953"/><feFuncG type="table" tableValues="0.110 0.906"/><feFuncB type="table" tableValues="0.047 0.784"/></feComponentTransfer></filter><filter id="duo-r" color-interpolation-filters="sRGB"><feColorMatrix type="saturate" values="0"/><feComponentTransfer><feFuncR type="table" tableValues="0.290 0.965"/><feFuncG type="table" tableValues="0.165 0.925"/><feFuncB type="table" tableValues="0.180 0.871"/></feComponentTransfer></filter><filter id="duo-h" color-interpolation-filters="sRGB"><feColorMatrix type="saturate" values="0"/><feComponentTransfer><feFuncR type="table" tableValues="0.231 0.969"/><feFuncG type="table" tableValues="0.141 0.929"/><feFuncB type="table" tableValues="0.071 0.824"/></feComponentTransfer></filter><filter id="duo-n" color-interpolation-filters="sRGB"><feColorMatrix type="saturate" values="0"/><feComponentTransfer><feFuncR type="table" tableValues=".141 .957"/><feFuncG type="table" tableValues=".078 .918"/><feFuncB type="table" tableValues=".047 .847"/></feComponentTransfer></filter>
</svg>
<header id="top">
 <div class="ctl"><a class="key" href="https://github.com/tworekrobert" target="_blank" rel="noopener noreferrer" aria-label="GitHub" title="GitHub"><i class="ic" style="--m:var(--i-github)"></i></a><a class="key" href="https://linkedin.com/in/tworekrobert" target="_blank" rel="noopener noreferrer" aria-label="LinkedIn" title="LinkedIn"><i class="ic" style="--m:var(--i-linkedin)"></i></a></div>
 <div class="ctl">
  <button class="key" id="snd-btn" aria-pressed="true"></button>
  <button class="key" id="lang-btn">PL</button>
  <button class="key" id="theme-btn"></button>
  <button class="key" id="facts-btn"></button>
 </div>
</header>
<main id="stage">
 <div id="deck"><div id="cards"></div></div>
 <button class="key side l" id="prev"><i class="ic" style="--m:var(--i-left)"></i></button>
 <button class="key side r" id="next"><i class="ic" style="--m:var(--i-right)"></i></button>
</main>
<nav id="rail" aria-label="Cards"></nav>
<div id="lb" class="ov" role="dialog" aria-modal="true"><button class="key x" aria-label="Close"><i class="ic" style="--m:var(--i-g-close)"></i></button><button class="key p" aria-label="Previous"><i class="ic" style="--m:var(--i-left)"></i></button><img alt=""><div class="cp"></div><button class="key n" aria-label="Next"><i class="ic" style="--m:var(--i-right)"></i></button></div>
{facts}
<div id="toast" role="status" aria-live="polite"></div>
<script>
{js}
</script>
</body>
</html>
'''
open(OUT,'w',encoding='utf8').write(html)
print('wrote',OUT,len(html))
