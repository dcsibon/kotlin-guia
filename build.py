from pathlib import Path
import subprocess,re,html,base64
root=Path(__file__).resolve().parent
body=subprocess.run(['pandoc','-f','gfm','-t','html5','--section-divs','--highlight-style=pygments','guia-kotlin.md'],cwd=root,check=True,capture_output=True,text=True).stdout
# Retain the original title anchor for shared links.
body=body.replace('id="kotlin---repaso-general-del-lenguaje"','id="kotlin--repaso-general-del-lenguaje"',1)
sections=re.findall(r'<section id="([^"]+)"\s+class="level2">\s*<h2>(.*?)</h2>',body,re.S)
assert len(sections)==20,sections
# Keep historical chapter URLs: chapter 1 is new, previous chapters retain their IDs.
links=[]
for i,(old,title) in enumerate(sections,1):
 anchor={1:'preparacion-entorno',19:'y-ahora',20:'reto'}.get(i,f'capitulo-{i-1}')
 body=body.replace(f'id="{old}"',f'id="{anchor}"',1)
 clean_title=re.sub(r"^\d+\.\s*","",title)
 links.append(f'<a href="#{anchor}"><span class="num">{i:02d}</span><span>{clean_title}</span></a>')
# Preserve links to the old numbered subsections after renumbering.
body=re.sub(r'(<section id="([^"]+)" class="level3">\s*)(<h3>(\d+)\.(\d+)\. .*?</h3>)',lambda m: (m[1]+m[3]) if int(m[4])>=19 else m[1]+f'<span id="{int(m[4])-1}{m[5]}-'+re.sub(r'^\d+-','',m[2])+'" class="legacy-anchor" aria-hidden="true"></span>'+m[3],body,flags=re.S)
body=body.replace('id="135-estructuras-bidimensionales" class="legacy-anchor"','id="135-arrays-bidimensionales" class="legacy-anchor"')
# Source remains a standard Markdown link; the web version displays a prominent card.
body,n=re.subn(r'<p><strong><a href="intellij-idea\.html">Abrir guía visual de IntelliJ\s+IDEA</a></strong></p>', '<a class="guide-card" href="intellij-idea.html"><span class="guide-title">Guía de IntelliJ IDEA</span><span class="guide-subtitle">Creación, configuración y apertura de proyectos Kotlin/JVM.</span><span class="guide-button">Abrir guía visual de IntelliJ IDEA</span></a>',body,count=1)
assert n==1, 'No se encontró el enlace a IntelliJ IDEA'
# Style the introductory illustration and the three paragraphs as a coherent header.
body,n=re.subn(r'<p><img src="assets/cabecera-kotlin-elias\.webp"\s+alt="([^"]*)"\s*/></p>',r'<img class="hero-banner" src="assets/cabecera-kotlin-elias.webp" alt="\1" fetchpriority="high">',body,count=1)
assert n==1, 'No se encontró la imagen de cabecera'
body=re.sub(r'(<img class="hero-banner"[^>]+>)(\s*<p>.*?</p>\s*<p>.*?</p>\s*<p>.*?</p>)',r'\1<div class="intro">\2</div>',body,count=1,flags=re.S)
# Inline images make the HTML completely standalone.
for svg in (root/'assets').glob('*.svg'):
 data=base64.b64encode(svg.read_bytes()).decode()
 body=body.replace(f'src="assets/{svg.name}"',f'src="data:image/svg+xml;base64,{data}"')
body=re.sub(r'<blockquote>\s*<p><strong>Aclaración',r'<blockquote class="clarification"><p><strong>Aclaración',body)
css=r"""
:root{color-scheme:light;--surface:#fff;--page:#f4f6fb;--ink:#1e2739;--muted:#596479;--border:#dce1ec;--accent:#5d43b5;--accent-soft:#f0ebff;--code:#161f32;--code-ink:#e6edf9}
*{box-sizing:border-box}html{scroll-behavior:smooth;scroll-padding-top:82px}body{margin:0;color:var(--ink);background:var(--page);font:16px/1.65 system-ui,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif}a{color:var(--accent);text-decoration-thickness:1px;text-underline-offset:3px}a:hover{color:#3f278d}button,input{font:inherit}button{cursor:pointer}button:focus-visible,a:focus-visible,input:focus-visible{outline:3px solid #a68eff;outline-offset:3px}.topbar{position:sticky;top:0;z-index:10;min-height:64px;background:#1f2840;color:white;display:flex;align-items:center;justify-content:space-between;padding:12px clamp(16px,3vw,40px);gap:14px;box-shadow:0 2px 8px #11192d20}.brand{display:flex;gap:12px;align-items:center;white-space:nowrap;font-size:17px;font-weight:650;letter-spacing:-.3px}.brandmark{width:26px;height:26px;display:inline-block;background:linear-gradient(145deg,#b397ff 0%,#8553ff 53%,#ffb355 100%);clip-path:polygon(0 0,100% 0,49% 50%,100% 100%,0 100%)}.topbar a{color:#eeeaff;text-decoration:none;font-size:13px;font-weight:600}.actions{display:flex;gap:20px;align-items:center}.actions a:hover{text-decoration:underline}.layout{max-width:1510px;margin:auto;display:grid;grid-template-columns:292px minmax(0,1fr);align-items:start;gap:clamp(22px,3vw,56px);padding:24px clamp(16px,3vw,40px) 55px}.sidebar{position:sticky;top:88px;max-height:calc(100vh - 105px);overflow-y:auto;border-radius:14px;background:var(--surface);border:1px solid var(--border);padding:17px 12px;scrollbar-width:thin}.sidebar summary{list-style:none;padding:0 9px 10px;font-weight:750;color:#35415b;font-size:14px;letter-spacing:.04em;text-transform:uppercase;cursor:default}.sidebar summary::-webkit-details-marker{display:none}.sidebar input{display:block;width:100%;margin:0 0 10px;border:1px solid #cdd4e4;border-radius:8px;padding:8px 10px;background:#f7f8fb;color:var(--ink);font-size:14px}.sidebar nav{display:grid;gap:2px}.sidebar nav a{display:flex;align-items:baseline;gap:9px;padding:7px 9px;color:#3c4861;line-height:1.35;font-size:13px;border-radius:7px;text-decoration:none}.sidebar nav a:hover,.sidebar nav a.active{background:var(--accent-soft);color:#4b329d}.num{font-variant-numeric:tabular-nums;color:#7965b5;font-size:11px;font-weight:750;flex:0 0 20px}.sidebar nav a[hidden]{display:none}.main{min-width:0;max-width:1000px;width:100%;margin:0 auto}.main>section.level1{padding:32px clamp(18px,4vw,48px) 40px;background:var(--surface);border:1px solid var(--border);border-radius:16px;box-shadow:0 9px 28px #24304a08}.main h1{font-size:clamp(30px,5vw,47px);letter-spacing:-.05em;line-height:1.12;margin:0 0 18px;font-weight:760;color:#202942}.main img.hero-banner{width:100%;aspect-ratio:3.3/1;height:auto;object-fit:cover;object-position:center;border-radius:12px;margin:0 0 23px}.main .intro{font-size:17px;color:var(--muted)}.main .intro p{max-width:78ch}.main h2{color:#2e2354;font-size:clamp(23px,3vw,31px);letter-spacing:-.025em;line-height:1.2;margin:0 0 21px}.main h3{margin:29px 0 12px;font-size:20px;color:#34405b;line-height:1.3;letter-spacing:-.018em}.level2{margin-top:42px;padding-top:30px;border-top:2px solid #e8e4f4;scroll-margin-top:85px}.main p{margin:12px 0}.main ul{padding-left:23px}.main li{margin:6px 0}strong{font-weight:690}code{font:0.91em/1.5 ui-monospace,SFMono-Regular,Consolas,"Liberation Mono",monospace;color:#50359d;background:#f1eef9;padding:2px 5px;border-radius:4px;overflow-wrap:anywhere}pre{margin:0;overflow:auto;padding:17px 20px 20px;background:var(--code);color:var(--code-ink);font:14px/1.55 ui-monospace,SFMono-Regular,Consolas,"Liberation Mono",monospace;white-space:pre;border-radius:0 0 10px 10px;tab-size:4;max-width:100%}pre code{font:inherit;color:inherit;background:none;padding:0;white-space:pre;overflow-wrap:normal}pre code span{white-space:pre}div.sourceCode{overflow-x:auto;margin:0}.codeblock{margin:15px 0 20px;border-radius:10px;overflow:hidden;border:1px solid #303e57;background:var(--code)}.codehead{display:flex;justify-content:space-between;align-items:center;background:#26334d;border-bottom:1px solid #3c4963;padding:6px 14px;color:#bdcae5;font-size:11px;font-weight:600;letter-spacing:.055em;text-transform:uppercase}.copy{font-size:12px;color:#f0f3ff;background:#344462;border:1px solid #596b8f;border-radius:6px;padding:4px 10px;letter-spacing:0;text-transform:none}.copy:hover{background:#465b7b}.sourceCode .kw,.sourceCode .cf{color:#d9a6ff;font-weight:650}.sourceCode .dt,.sourceCode .bu{color:#8fcbff}.sourceCode .st,.sourceCode .ch,.sourceCode .ss{color:#a7e4bf}.sourceCode .co,.sourceCode .do,.sourceCode .cv{color:#97a9c5;font-style:italic}.sourceCode .dv,.sourceCode .fl,.sourceCode .bn{color:#ffc47a}.sourceCode .fu{color:#a5c9ff}.sourceCode .op{color:#e5ddff}.sourceCode .va,.sourceCode .at{color:#e9d8fa}.sourceCode .ot{color:#c6a9f6}.tablewrap{overflow-x:auto;max-width:100%;margin:17px 0 23px;border:1px solid var(--border);border-radius:10px}table{border-collapse:collapse;width:100%;min-width:390px;font-size:14px;margin:0}th,td{text-align:left;padding:10px 12px;border-bottom:1px solid #dfe5f0;vertical-align:top}thead th{background:#e8eaf5;color:#323b54;font-weight:700;font-size:13px}tbody tr:nth-child(even){background:#f8f9fc}tbody tr:last-child td{border-bottom:0}td code{white-space:normal}.guide-card{display:flex;flex-direction:column;align-items:flex-start;gap:8px;margin:18px 0 24px;padding:20px 22px;background:#f6f3ff;border:1px solid #dcd1fa;border-radius:12px;color:#31265a;text-decoration:none}.guide-card:hover{background:#eee8fb;border-color:#ab98de}.guide-title{font-size:20px;font-weight:730;color:#352966}.guide-subtitle{font-size:14px;color:#596479}.guide-button{display:inline-block;margin-top:3px;padding:8px 13px;background:#5d43b5;color:white;border-radius:7px;font-size:14px;font-weight:650}.legacy-anchor{display:block;height:0;scroll-margin-top:85px}[id="43-otros-tipos-especiales"] table th:first-child,[id="43-otros-tipos-especiales"] table td:first-child{width:7.5rem;min-width:7.5rem;white-space:nowrap}[id="43-otros-tipos-especiales"] table td:first-child code{white-space:nowrap;overflow-wrap:normal;word-break:normal}blockquote{margin:22px 0;padding:16px 21px;background:#f5f2ff;border-left:4px solid #8064d0;border-radius:0 10px 10px 0;color:#332853}blockquote p:first-child{margin-top:0}blockquote p:last-child{margin-bottom:0}.clarification strong{color:#4c309f}.main figure{margin:22px 0;max-width:100%}.main img{display:block;max-width:100%;height:auto;width:min(100%,720px);margin:16px auto}figcaption{text-align:center;color:var(--muted);font-size:13px;margin-top:8px}.main hr{margin:28px 0;border:0;border-top:1px solid var(--border)}.backtop{position:fixed;bottom:18px;right:18px;border:1px solid #cfc5ef;background:#fff;color:#543bab;border-radius:50%;width:46px;height:46px;display:grid;place-items:center;text-decoration:none;box-shadow:0 5px 16px #2f22551a;z-index:8;font-size:20px}.skip{position:absolute;left:8px;top:-60px;z-index:20;background:white;padding:10px;color:#2d1f6b}.skip:focus{top:8px}.footer{font-size:13px;color:var(--muted);padding:16px 0;text-align:center}.no-match{font-size:13px;color:var(--muted);padding:8px}.no-match[hidden]{display:none}
@media(max-width:850px){.layout{grid-template-columns:1fr;gap:15px;padding:16px 12px 40px}.sidebar{position:static;max-height:none;padding:14px}.sidebar summary{cursor:pointer;padding:0 4px;display:flex;justify-content:space-between}.sidebar summary:after{content:"▾";font-size:16px;color:var(--accent)}.sidebar details[open] summary{margin-bottom:11px}.sidebar details:not([open]) summary:after{content:"▸"}.sidebar nav{grid-template-columns:repeat(auto-fit,minmax(215px,1fr))}.main>section.level1{padding:25px 20px}.topbar .actions{gap:12px}.brand{font-size:15px}.topbar a{font-size:12px}.main .level2{margin-top:32px;padding-top:25px}table{min-width:360px}.main pre{font-size:12.5px;padding:15px}.backtop{width:40px;height:40px}}@media(max-width:430px){.topbar{padding:10px 12px}.topbar .actions a:first-child{display:none}.main>section.level1{padding:23px 15px}.sidebar nav{grid-template-columns:1fr}.main h1{font-size:34px}}
@media print{body{background:white;color:black;font-size:10pt}.topbar,.sidebar,.backtop,.copy,.footer,.skip{display:none!important}.layout{display:block;padding:0}.main{max-width:none}.main>section.level1{border:none;box-shadow:none;padding:0}.level2{break-before:page;border:0;padding:0}.main h2,.main h3{break-after:avoid}.codeblock,table,figure,blockquote{break-inside:avoid}.codehead{background:#eee;color:#222}pre{background:#f3f5f9;color:#111;white-space:pre-wrap;overflow-wrap:anywhere}pre code span{white-space:pre-wrap!important;color:#111!important}a{color:#222}table{min-width:0}.tablewrap{overflow:visible}.main img{max-height:420px;object-fit:contain}}
"""
css += r"""

.elias-card{display:grid;grid-template-columns:minmax(180px,0.83fr) minmax(0,1.3fr);gap:20px;align-items:center;background:linear-gradient(135deg,#f3f0ff,#eef5ff);border:1px solid #dcd7f2;border-radius:16px;padding:22px 24px;margin:12px 0 25px;overflow:hidden}.main .elias-img{width:100%;margin:auto;max-height:300px;object-fit:contain;filter:drop-shadow(0 5px 5px #25366213)}.speech{position:relative;background:white;border:1px solid #dcd4f3;border-radius:14px;padding:24px;box-shadow:0 6px 16px #2c23560a}.speech:before{content:"";position:absolute;left:-10px;top:50%;width:18px;height:18px;background:white;border-left:1px solid #dcd4f3;border-bottom:1px solid #dcd4f3;transform:rotate(45deg)}.speech .shout{font-size:clamp(23px,3vw,34px);line-height:1.18;color:#4f319b;font-weight:800;letter-spacing:-.03em}.speech p{margin:12px 0}.speech p:last-child{margin-bottom:0}.speech .sign{font-size:13px;color:var(--muted);font-weight:650}.intro-reto{font-size:17px}.diff{display:inline-block;padding:3px 8px;border-radius:5px;font-weight:650;font-size:12px;white-space:nowrap}.easy{background:#e2f5e9;color:#216644}.medium{background:#fff0d6;color:#81521a}.high{background:#fbe2e2;color:#8f3030}.prompt-card{display:grid;grid-template-columns:1fr auto;align-items:center;gap:12px;padding:20px 24px;margin:20px 0;background:#f6f3ff;border:1px solid #dcd1fa;border-radius:12px}.prompt-card h3{margin:0 0 7px!important;color:#352966}.prompt-card p{margin:0!important;font-size:14px;color:#596479}.btn{display:inline-block;padding:10px 15px;border:0;border-radius:8px;color:#fff;background:#5d43b5;text-decoration:none;font-weight:650;font-size:14px;cursor:pointer}.btn:hover{background:#49309b;color:white}.level-boxes{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin:20px 0}.level-box{background:#f7f8fb;border:1px solid #dce1ec;border-radius:10px;padding:14px}.level-box strong{color:#4b329d}.level-box p{font-size:14px;color:#596479;margin:7px 0 0}.prompt-tools{position:sticky;top:64px;background:#fff;padding:12px 0 10px;z-index:5;display:flex;align-items:center;gap:12px;border-bottom:1px solid #e8e4f4;margin-bottom:20px}.prompt-content{max-width:80ch}.prompt-content h2{margin-top:25px;font-size:23px;margin-bottom:8px}.prompt-page textarea{position:absolute;left:-9999px}.game-table th:nth-child(2){width:145px}.game-table td:first-child{font-weight:650}.game-table td{vertical-align:middle}
@media(max-width:680px){.elias-card{grid-template-columns:1fr;gap:9px;padding:18px}.main .elias-img{max-height:230px}.speech:before{display:none}.speech{padding:18px}.prompt-card{grid-template-columns:1fr}.prompt-card .btn{width:fit-content}.level-boxes{grid-template-columns:1fr}.prompt-tools{top:62px}.game-table{min-width:0}.game-table td,.game-table th{padding:8px 7px;font-size:12px}.diff{font-size:11px}}

"""
css += r"""
.reto-aviso{margin:24px 0;padding:20px 24px;border:1px solid #e8c27d;border-left:5px solid #d09134;background:#fff8e9;border-radius:10px;color:#47351e}.reto-aviso .reto-aviso-title{margin:0 0 12px;font-size:21px;font-weight:780;line-height:1.3;color:#7a4513}.reto-aviso ol{padding-left:23px;margin:12px 0}.reto-aviso li{margin:8px 0}.reto-aviso kbd{font-family:inherit;font-size:.9em;padding:1px 5px;border:1px solid #dfcfb3;border-bottom-width:2px;border-radius:4px;background:#fffefa}.reto-aviso .reto-aviso-source{margin:12px 0 0;font-size:13px;color:#705337}.reto-aviso p:last-child{margin-bottom:0}
@media(max-width:680px){.reto-aviso{padding:17px 15px}.reto-aviso .reto-aviso-title{font-size:19px}}
"""
js=r"""
(()=>{const details=document.querySelector('#contents');const mobile=matchMedia('(max-width:850px)');if(mobile.matches)details.open=false;
details.querySelector('summary').addEventListener('click',e=>{if(!mobile.matches){e.preventDefault();details.open=true}if(location.hash!=='#inicio')history.replaceState(null,'','#inicio');window.scrollTo({top:0,behavior:'smooth'})});
const links=[...document.querySelectorAll('#chapter-nav a')];const search=document.querySelector('#chapter-search');const norm=s=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();search.addEventListener('input',()=>{let q=norm(search.value.trim());let count=0;links.forEach(a=>{a.hidden=!norm(a.innerText).includes(q);if(!a.hidden)count++});document.querySelector('#no-match').hidden=!!count});
links.forEach(a=>a.addEventListener('click',()=>{if(matchMedia('(max-width:850px)').matches)details.open=false}));
const chapters=[...document.querySelectorAll('section.level2')];let scheduled=false;function active(){let current=chapters[0];for(const s of chapters){if(s.getBoundingClientRect().top<=150)current=s;else break}links.forEach(a=>{let yes=a.hash==='#'+current.id;a.classList.toggle('active',yes);if(yes)a.setAttribute('aria-current','location');else a.removeAttribute('aria-current')});scheduled=false}window.addEventListener('scroll',()=>{if(!scheduled){scheduled=true;requestAnimationFrame(active)}},{passive:true});active();
document.querySelectorAll('main table').forEach(t=>{let w=document.createElement('div');w.className='tablewrap';t.before(w);w.append(t)});
document.querySelectorAll('main pre').forEach(pre=>{let source=pre.parentElement.classList.contains('sourceCode')?pre.parentElement:pre;let block=document.createElement('div');block.className='codeblock';let head=document.createElement('div');head.className='codehead';let lang=[...pre.classList,...pre.querySelector('code').classList].find(c=>['kotlin','python','java','text'].includes(c))||'Código';let label=document.createElement('span');label.textContent=lang;let b=document.createElement('button');b.type='button';b.className='copy';b.textContent='Copiar código';b.onclick=async()=>{let value=pre.querySelector('code').innerText;try{await navigator.clipboard.writeText(value)}catch(e){let ta=document.createElement('textarea');ta.value=value;ta.style.position='fixed';ta.style.opacity='0';document.body.append(ta);ta.select();let ok=document.execCommand('copy');ta.remove();if(!ok){b.textContent='Selecciona el código';return}}b.textContent='Copiado';setTimeout(()=>b.textContent='Copiar código',1500)};head.append(label,b);source.before(block);block.append(head,source)})
})();
"""
guide_css=css+r"""
.topbar .brand{color:#fff;font-size:17px;font-weight:650;text-decoration:none}.topbar .brand:hover{color:#fff;text-decoration:underline}.sidebar summary{cursor:pointer}.sidebar summary:hover{color:var(--accent)}.sidebar summary:focus-visible{outline:3px solid #a68eff;outline-offset:3px}@media(max-width:850px){.topbar .brand{font-size:15px}}

@media(max-width:430px){.topbar .actions{flex-direction:column;align-items:flex-end;gap:3px}.topbar .actions a:first-child{display:inline}}
"""
out='<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="description" content="Guía de referencia de Kotlin para Programación, 1.º DAW/DAM: tipos, control de flujo, funciones, colecciones y ejemplos."><title>Kotlin - Repaso general del lenguaje</title><style>'+guide_css+'</style></head><body id="inicio"><a class="skip" href="#contenido">Saltar al contenido</a><header class="topbar"><a class="brand" href="#inicio" aria-label="Kotlin · Guía — volver al inicio"><span class="brandmark" aria-hidden="true"></span>Kotlin · Guía</a><div class="actions"><a href="https://play.kotlinlang.org/" target="_blank" rel="noopener">Kotlin Playground ↗</a><a href="https://kotlinlang.org/docs/home.html" target="_blank" rel="noopener">Documentación ↗</a></div></header><div class="layout"><aside class="sidebar"><details id="contents" open><summary>Índice</summary><input type="search" id="chapter-search" placeholder="Buscar apartado…" aria-label="Buscar apartado"><nav id="chapter-nav" aria-label="Capítulos">'+''.join(links)+'</nav><div id="no-match" class="no-match" hidden>Ningún apartado coincide.</div></details></aside><main id="contenido" class="main">'+body+'<footer class="footer">Programación · 1.º DAW/DAM</footer></main></div><a class="backtop" href="#inicio" aria-label="Volver arriba" title="Volver arriba">↑</a><script>'+js+'</script></body></html>'
(root/'index.html').write_text(out,encoding='utf-8')
(root/'.nojekyll').write_text('')
print('20 secciones; ',len(out),'caracteres')

# Build the independent student prompt from its Markdown source.
prompt=(root/'prompt-tutor-kotlin.md').read_text(encoding='utf-8')
prompt_body=subprocess.run(['pandoc','-f','gfm','-t','html5','prompt-tutor-kotlin.md'],cwd=root,check=True,capture_output=True,text=True).stdout
prompt_title='Mi tutor de programación en Kotlin'
assert prompt.startswith('# '+prompt_title+'\n')
prompt_body=re.sub(r'^<h1(?:\s[^>]*)?>.*?</h1>\s*','',prompt_body,count=1,flags=re.S)
tutor_ide=r"""
<section class="tutor-ide" aria-labelledby="usar-tutor-ide">
<h2 id="usar-tutor-ide">Utiliza el tutor desde IntelliJ IDEA</h2>
<p>Si quieres programar y conversar con tu tutor a la vez, puedes utilizar el <strong>AI Chat</strong> del propio IDE:</p>
<ol>
<li>Abre el proyecto. Si no tienes AI Assistant, instálalo desde <strong>Settings → Plugins → Marketplace</strong> (JetBrains AI Assistant) y activa el acceso a la IA si te lo solicita.</li>
<li>Abre <strong>AI Chat</strong> en la barra lateral, despliega el selector de modo (por ejemplo, Codex) y elige <strong>Chat</strong>. Inicia una conversación nueva con <strong>New Chat</strong>.</li>
<li>Pulsa <strong>Copiar prompt</strong> y pégalo como primer mensaje. Continúa la conversación mientras programas.</li>
</ol>
<p class="tutor-ide-warning"><strong>Usa Chat, no un agente.</strong> No queremos que Codex, Junie u otro agente escriban o modifiquen tus archivos por ti. Mantén también desactivado <em>Inline Code Completion</em>, como se indica en el reto.</p>
<h3>¿Has terminado una función o tienes un error?</h3>
<p>Selecciona el código de la función en el editor y adjúntalo al chat: escribe <code>@selection</code> (selección), <code>@thisFile</code> (fichero abierto) o utiliza el botón de adjuntar (<strong>+</strong>) para elegir un fichero. Comprueba que has añadido el código correcto antes de enviar la consulta.</p>
<blockquote><p>«He terminado esta función. Revísala, ayúdame a detectar posibles problemas y propón casos de prueba, pero no la reescribas».</p></blockquote>
<p>También puedes compartir un mensaje del compilador, plantear tu idea o pedir una pista. El chat puede leer el código que le compartas y orientarte; tú decides, escribes y ejecutas los cambios. Si no tienes acceso a AI Chat, utiliza una conversación normal con tu IA y pega el fragmento necesario. No compartas contraseñas ni datos personales.</p>
<p class="tutor-ide-source">La disponibilidad y las opciones pueden variar según la versión y el plan de IA. <a href="https://www.jetbrains.com/help/ai-assistant/chat-mode.html">Documentación de AI Chat</a>.</p>
</section>
"""
prompt_css=css+r"""
.main img.hero-banner{width:100%;height:auto;aspect-ratio:3/1;object-fit:contain;border-radius:12px;margin:0 0 23px}
.tutor-ide{padding:20px 24px;margin:20px 0 28px;background:#f7f5ff;border:1px solid #dcd1fa;border-radius:12px}.main .tutor-ide h2{font-size:23px;margin:0 0 12px}.main .tutor-ide h3{margin:18px 0 8px;font-size:18px}.tutor-ide ol{padding-left:23px}.tutor-ide-warning{padding:12px 15px;background:#fff8e9;border-left:4px solid #d09134;border-radius:5px}.tutor-ide blockquote{margin:12px 0;background:#fff}.tutor-ide .tutor-ide-source{font-size:13px;color:var(--muted);margin-bottom:0}@media(max-width:680px){.tutor-ide{padding:16px}}

.layout.prompt-layout{display:block;max-width:1070px}.prompt-page .btn{font:inherit;font-weight:650;font-size:14px;cursor:pointer}.prompt-page .prompt-tools{flex-wrap:wrap;margin-top:8px;top:64px}.prompt-page .prompt-content{max-width:80ch}.prompt-page .prompt-intro{font-size:17px;color:var(--muted)}.prompt-page .return{display:inline-block;font-size:14px;margin-bottom:12px}.prompt-page .prompt-tools .btn:hover{color:white}.prompt-page #copy-status{font-size:13px;color:var(--muted)}@media(max-width:680px){.prompt-page .prompt-tools{top:58px}.prompt-page .prompt-tools .btn{font-size:13px}.topbar .actions a:first-child{display:inline}}
"""
prompt_css+=r"""

/* Adaptación a pantallas pequeñas: acciones legibles y contenido sin desbordamientos. */
@media screen and (max-width:850px){
  html{-webkit-text-size-adjust:100%;text-size-adjust:100%}
  .layout.prompt-layout{width:100%;min-width:0;padding:16px 12px 40px}
  .prompt-layout .main,.prompt-page,.prompt-page .prompt-content,.prompt-page .tutor-ide{min-width:0;max-width:100%;overflow-wrap:anywhere}
  .topbar .brand{min-width:0;white-space:normal;flex:1}
  .topbar .brandmark{flex-shrink:0}
  .topbar .actions{min-width:0;max-width:44%;text-align:right}
  .topbar .actions a{white-space:normal;overflow-wrap:anywhere}
  .prompt-page .return{max-width:100%}
  .prompt-page textarea{top:0;left:0;width:1px;height:1px;padding:0;border:0;overflow:hidden;clip-path:inset(50%);white-space:nowrap}
  .prompt-page .prompt-tools{min-width:0;max-width:100%;top:64px}
  .prompt-page .prompt-tools .btn{min-width:0;max-width:100%;white-space:normal;overflow-wrap:anywhere;text-align:center}
}
@media screen and (max-width:680px){
  .prompt-page .prompt-tools{position:static;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px;padding:10px 0}
  .prompt-page .prompt-tools .btn{width:100%;padding:10px 8px;line-height:1.35}
  .prompt-page #copy-status{grid-column:1/-1}
  .prompt-page #copy-status:empty{display:none}
}
@media screen and (max-width:430px){
  .topbar{padding:10px 12px;gap:8px}
  .topbar .brand{font-size:15px;gap:8px}
  .topbar .brandmark{width:22px;height:22px}
  .main .prompt-page h1{font-size:clamp(28px,8.5vw,34px)}
  .prompt-page .tutor-ide{padding:14px}
  .prompt-page .tutor-ide ol{padding-left:19px}
  .prompt-page blockquote{padding:12px 14px}
}
@media screen and (max-width:350px){
  .prompt-page .prompt-tools{grid-template-columns:minmax(0,1fr)}
}
"""
prompt_js=r"""
const promptText=document.getElementById("prompt-raw");
document.getElementById("copy-prompt").addEventListener("click",async()=>{
  let copied=false;
  try { await navigator.clipboard.writeText(promptText.value); copied=true; }
  catch(e) { try { promptText.select(); copied=document.execCommand("copy"); } catch(e) {} }
  document.getElementById("copy-status").textContent=copied?"Prompt copiado":"No se pudo copiar. Descarga el archivo.";
});
"""
prompt_out='<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="description" content="Prompt para aprender Kotlin con ayuda guiada y progresiva."><title>'+prompt_title+'</title><style>'+prompt_css+'</style></head><body id="inicio"><a class="skip" href="#contenido">Saltar al contenido</a><header class="topbar"><div class="brand"><span class="brandmark" aria-hidden="true"></span>Kotlin · Tutor</div><div class="actions"><a href="index.html#reto">Volver a la guía</a></div></header><div class="layout prompt-layout"><main class="main" id="contenido"><section class="level1 prompt-page"><a class="return" href="index.html#reto">← Volver al reto</a><h1>'+prompt_title+'</h1><img class="hero-banner" src="assets/cabecera-tutor-elias.webp" width="1800" height="600" alt="Ilustración de un tutor de programación, un portátil, una conversación y ElIAs pensando"><p class="prompt-intro">Copia el prompt completo y pégalo en una nueva conversación con tu IA.</p><div class="prompt-tools"><button class="btn" type="button" id="copy-prompt">Copiar prompt</button><a class="btn" href="prompt-tutor-kotlin.md" download>Descargar Markdown</a><span role="status" id="copy-status" aria-live="polite"></span></div>'+tutor_ide+'<div class="prompt-content">'+prompt_body+'</div><textarea id="prompt-raw" readonly aria-label="Prompt completo" tabindex="-1">'+html.escape(prompt)+'</textarea><a class="return" href="index.html#reto">← Volver al reto</a><footer class="footer">Programación · 1.º DAW/DAM</footer></section></main></div><script>'+prompt_js+'</script></body></html>'
(root/'prompt-tutor-kotlin.html').write_text(prompt_out,encoding='utf-8')
