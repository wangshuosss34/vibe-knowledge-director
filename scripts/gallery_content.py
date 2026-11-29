"""Static content for the style gallery: CSS, 12 Jianying previews, and the detail-panel JS.

Kept separate from build_style_gallery.py so the generator stays readable.
No upstream images or sample reels are embedded here; every preview is CSS/SVG drawn from the spec.
"""

CSS = r"""
:root{
  --ink:#08080a; --ink2:#0e0e10; --paper:#f2ead9; --paper2:#cfc4ae;
  --gold:#c9a45c; --gold2:#e8d39a; --red:#a8322a;
  --muted:#8d8576; --line:rgba(201,164,92,.24); --line2:rgba(255,255,255,.07);
  --serif:"Songti SC","Noto Serif SC","Source Han Serif SC","STSong","SimSun",serif;
  --sans:"Segoe UI","PingFang SC","Microsoft YaHei","Noto Sans SC",sans-serif;
  --mono:"Cascadia Mono","SFMono-Regular","Consolas","Liberation Mono",monospace;
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--ink);color:var(--paper);font-family:var(--sans);-webkit-font-smoothing:antialiased;overflow-x:hidden}
body::before{content:"";position:fixed;inset:0;z-index:0;pointer-events:none;opacity:.24;
  background-image:radial-gradient(rgba(255,255,255,.055) 1px,transparent 1px);
  background-size:3px 3px;mix-blend-mode:screen}
button,input,select{font:inherit}
a{color:inherit;text-decoration:none}
::selection{background:var(--gold);color:var(--ink)}
.wrap{max-width:1480px;margin:0 auto;padding:0 5vw;position:relative;z-index:1}

/* ---------- hero ---------- */
.hero{position:relative;padding:72px 0 62px;border-bottom:1px solid var(--line);overflow:hidden}
.hero::before{content:"47";position:absolute;right:-1.5vw;top:-8vw;font:700 clamp(260px,34vw,560px)/1 var(--serif);
  color:transparent;-webkit-text-stroke:1px rgba(201,164,92,.11);letter-spacing:-.08em;pointer-events:none}
.hero::after{content:"";position:absolute;left:0;right:0;bottom:0;height:1px;
  background:linear-gradient(90deg,transparent,var(--gold),transparent);opacity:.4}
.hero-grid{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(310px,.85fr);gap:5vw;align-items:end}
.eyebrow{font:10px/1.4 var(--mono);letter-spacing:.32em;color:var(--gold);text-transform:uppercase}
h1{margin:18px 0 22px;font:600 clamp(44px,6.2vw,88px)/1.04 var(--serif);letter-spacing:-.03em;color:#f6efe1}
h1 em{font-style:normal;color:var(--gold)}
.lede{max-width:680px;margin:0;color:#b9b1a0;font-size:16px;line-height:1.95}
.lede b{color:#e8decb;font-weight:600}
.hero-actions{display:flex;gap:10px;flex-wrap:wrap;margin-top:30px}
.btn{display:inline-flex;align-items:center;gap:8px;padding:11px 17px;border:1px solid #3a352d;
  color:#d8cebc;font-size:12px;letter-spacing:.06em;transition:.2s;background:rgba(255,255,255,.02)}
.btn:hover{border-color:var(--gold);color:var(--paper);transform:translateY(-1px)}
.btn.primary{background:var(--gold);border-color:var(--gold);color:#131007;font-weight:700}
.btn.primary:hover{background:var(--gold2);border-color:var(--gold2);color:#131007}
.stats{display:flex;gap:clamp(18px,3vw,42px);margin-top:38px;flex-wrap:wrap}
.stat b{display:block;font:600 34px/1 var(--serif);color:#f3ebdb}
.stat span{display:block;margin-top:7px;font:9px/1.3 var(--mono);letter-spacing:.18em;color:#7f7768;text-transform:uppercase}
.family-panel{border:1px solid var(--line);background:linear-gradient(160deg,rgba(201,164,92,.055),rgba(255,255,255,.012));padding:20px 20px 16px;position:relative}
.family-panel::before{content:"";position:absolute;left:-1px;top:-1px;width:46px;height:1px;background:var(--gold)}
.fp-head{display:flex;justify-content:space-between;align-items:baseline;margin-bottom:12px;font:9px/1 var(--mono);letter-spacing:.2em;color:var(--gold)}
.fp-head span:last-child{color:#6f685b}
.fam-row{display:grid;grid-template-columns:1fr 30px;gap:6px 10px;align-items:center;padding:7px 0;border-top:1px dashed rgba(201,164,92,.14)}
.fam-row .fn{display:flex;align-items:center;gap:8px;font-size:12px;color:#cfc4ae}
.fam-row .dot{width:6px;height:6px;border-radius:50%;flex:0 0 auto}
.fam-row .fc{font:10px/1 var(--mono);color:#8d8576;text-align:right}
.fam-row .bar{grid-column:1/-1;height:1px;background:rgba(255,255,255,.07);overflow:hidden}
.fam-row .bar i{display:block;height:100%;background:var(--gold);opacity:.65}
.fp-note{margin-top:12px;padding-top:11px;border-top:1px solid var(--line2);font:10px/1.7 var(--mono);color:#6f685b}

/* ---------- toolbar ---------- */
.toolbar{position:sticky;top:0;z-index:30;background:rgba(8,8,10,.88);backdrop-filter:blur(18px);border-bottom:1px solid var(--line)}
.toolbar-inner{max-width:1480px;margin:0 auto;padding:12px 5vw;display:flex;gap:12px;align-items:center;flex-wrap:wrap}
.search{flex:1 1 240px;position:relative;min-width:200px}
.search svg{position:absolute;left:12px;top:50%;transform:translateY(-50%);width:14px;height:14px;opacity:.45}
.search input{width:100%;padding:10px 12px 10px 34px;background:#111114;border:1px solid #2b2822;color:#f1e9da;outline:none;font-size:12px;letter-spacing:.02em;border-radius:2px}
.search input:focus{border-color:rgba(201,164,92,.7)}
.search input::placeholder{color:#6e675a}
.chips{display:flex;gap:6px;flex-wrap:wrap}
.chip{border:1px solid #2e2a23;background:transparent;color:#a9a091;padding:7px 11px;border-radius:999px;cursor:pointer;font-size:11px;letter-spacing:.04em;transition:.18s;white-space:nowrap}
.chip:hover{border-color:#5e5546;color:#ded3c0}
.chip.active{background:var(--gold);border-color:var(--gold);color:#100d07;font-weight:700}
.chip .n{opacity:.6;margin-left:4px;font-family:var(--mono);font-size:9px}
.toolbar select{background:#111114;border:1px solid #2b2822;color:#cfc4ae;padding:8px 26px 8px 10px;font-size:11px;outline:none;border-radius:2px;cursor:pointer}
.count{font:10px/1.4 var(--mono);color:#7f7768;white-space:nowrap;margin-left:auto}

/* ---------- sections / cards ---------- */
.section{padding:58px 0 12px;position:relative}
.section-head{display:flex;justify-content:space-between;align-items:flex-end;gap:24px;border-bottom:1px solid var(--line);padding-bottom:15px;margin-bottom:24px}
.section-head h2{margin:0;font:600 clamp(27px,3.4vw,44px)/1.1 var(--serif);letter-spacing:-.02em}
.section-head h2 small{display:block;margin-top:8px;font:9px/1.3 var(--mono);letter-spacing:.2em;color:var(--gold);font-weight:400}
.section-head p{max-width:620px;margin:0 0 2px;color:#8d8576;font-size:12px;line-height:1.8;text-align:right}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(292px,1fr));gap:16px}
.card{position:relative;background:var(--ink2);border:1px solid #24211c;overflow:hidden;cursor:pointer;transition:transform .3s,border-color .3s,box-shadow .3s;outline:none}
.card:hover,.card:focus-visible{transform:translateY(-4px);border-color:rgba(201,164,92,.6);box-shadow:0 22px 50px rgba(0,0,0,.42)}
.card[hidden]{display:none}
.preview{position:relative;aspect-ratio:16/9;overflow:hidden;background:var(--bg,#111)}
.card .preview::after{content:"";position:absolute;inset:0;pointer-events:none;box-shadow:inset 0 0 0 1px rgba(255,255,255,.04)}
.card-body{padding:14px 15px 13px;border-top:1px solid rgba(255,255,255,.055)}
.card-top{display:flex;justify-content:space-between;align-items:flex-start;gap:10px}
.card-top > div:last-child{display:flex;flex-wrap:wrap;gap:3px;justify-content:flex-end}
.card.trend-card .card-top{display:block}
.card.trend-card .card-top > div:last-child{margin-top:7px;justify-content:flex-start}
.card h3{margin:0 0 3px;font:600 19px/1.25 var(--serif);color:#f2ead9;letter-spacing:.01em}
.card .en{font:8px/1.2 var(--mono);letter-spacing:.2em;color:#776f61;text-transform:uppercase}
.card .one{margin:9px 0 11px;color:#a49b8b;font-size:12px;line-height:1.75;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;min-height:2.6em}
.card-meta{display:flex;align-items:center;gap:7px;flex-wrap:wrap;font:9px/1 var(--mono);color:#756d60;letter-spacing:.05em}
.badge{display:inline-flex;align-items:center;padding:3px 6px;border:1px solid #3b362d;font:9px/1 var(--mono);letter-spacing:.08em;color:#a9a091;white-space:nowrap}
.b-house{background:var(--gold);border-color:var(--gold);color:#100d07;font-weight:700}
.b-featured{border-color:rgba(201,164,92,.6);color:var(--gold2)}
.b-local{border-color:rgba(90,209,200,.55);color:#7fe0d7}
.b-enh{border-color:rgba(168,50,42,.55);color:#d98b82}
.b-exec{border-color:rgba(110,180,120,.45);color:#9bd3a2}
.b-trend{border-color:rgba(255,105,180,.45);color:#f3a4c5}
.b-go{margin-left:auto;color:#c9a45c;font:9px/1 var(--mono);letter-spacing:.06em;opacity:0;transform:translateX(-4px);transition:.25s}
.card:hover .b-go{opacity:1;transform:none}

/* ---------- generic style preview ---------- */
.style-preview{background:var(--bg);color:var(--fg)}
.style-preview .pv-noise{position:absolute;inset:0;opacity:.10;mix-blend-mode:overlay;
  background-image:radial-gradient(rgba(255,255,255,.7) .6px,transparent .6px);background-size:4px 4px}
.style-preview .pv-frame{position:absolute;inset:11px;border:1px solid var(--fg);opacity:.16}
.style-preview .pv-kicker{position:absolute;left:19px;top:17px;font:8px/1.4 var(--mono);letter-spacing:.18em;color:var(--fg);opacity:.62;text-transform:uppercase}
.style-preview .pv-name{position:absolute;left:19px;bottom:36px;max-width:80%;font:600 30px/1.12 var(--serif);color:var(--fg);letter-spacing:-.01em;text-shadow:0 2px 24px rgba(0,0,0,.18)}
.style-preview .pv-name.long{font-size:23px}
.style-preview .pv-en{position:absolute;left:20px;bottom:19px;font:7px/1 var(--mono);letter-spacing:.22em;color:var(--fg);opacity:.55}
.style-preview .pv-stamp{position:absolute;right:17px;bottom:17px;width:32px;height:32px;border:1px solid var(--a1);color:var(--a1);display:grid;place-items:center;font:600 14px/1 var(--serif);transform:rotate(-6deg);opacity:.92}
.style-preview .pv-num{position:absolute;right:14px;top:8px;font:700 62px/1 var(--serif);color:var(--fg);opacity:.075;letter-spacing:-.05em}
.style-preview .pv-art{position:absolute;right:-5%;top:13%;width:59%;aspect-ratio:1;opacity:.9;transition:transform .7s cubic-bezier(.2,.7,.2,1)}
.card:hover .style-preview .pv-art{transform:scale(1.05) rotate(2deg)}
.style-preview .pv-art i{position:absolute;display:block}
.style-preview .pv-art i:nth-child(1){left:10%;top:18%;width:60%;height:60%;border-radius:50%;background:var(--a1);opacity:.9}
.style-preview .pv-art i:nth-child(2){left:0;top:53%;width:74%;height:1px;background:var(--a2);transform:rotate(-24deg);opacity:.85}
.style-preview .pv-art i:nth-child(3){right:2%;bottom:4%;width:28%;height:28%;border:1px solid var(--a2);transform:rotate(14deg);opacity:.75}
.style-preview.is-house .pv-frame{border-color:var(--a1);opacity:.5}
.style-preview.is-house .pv-art i:nth-child(1){background:transparent;border:1px solid var(--a1);box-shadow:0 0 28px rgba(212,175,55,.2)}
.fam-东方 .pv-art i:nth-child(1){background:transparent;border:1px solid var(--a1);width:72%;height:72%;left:0;top:6%}
.fam-东方 .pv-art i:nth-child(2){width:1px;height:66%;left:16%;top:4%;transform:none;background:var(--a1);opacity:.55}
.fam-东方 .pv-art i:nth-child(3){width:18%;height:18%;right:0;bottom:8%;border-color:var(--a2);background:transparent}
.fam-暗场概念 .pv-art i:nth-child(1){background:radial-gradient(circle at 35% 30%,var(--a1),transparent 66%);filter:blur(2px);opacity:.85}
.fam-游戏 .pv-art i:nth-child(1){border-radius:0;width:22%;height:22%;left:16%;top:12%;box-shadow:26px 0 var(--a2),0 26px var(--a2);opacity:.9}
.fam-游戏 .pv-art i:nth-child(2){width:66%;height:2px;top:62%;transform:none;background:var(--a1);opacity:.5}
.fam-游戏 .pv-art i:nth-child(3){width:14%;height:14%;right:4%;bottom:18%;border:0;background:var(--a2);transform:none;opacity:.7}
.fam-剪辑与纪实 .pv-art i:nth-child(1){border-radius:0;width:92%;height:2px;left:0;top:27%;background:var(--a1);box-shadow:0 17px var(--a1),0 34px var(--a1);opacity:.55}
.fam-剪辑与纪实 .pv-art i:nth-child(2){width:24%;height:24%;left:42%;top:18%;border:2px solid var(--a2);border-radius:50%;background:transparent;transform:none;opacity:.8}
.fam-剪辑与纪实 .pv-art i:nth-child(3){width:34%;height:1px;right:0;bottom:18%;border:0;background:var(--a2);transform:none}
.fam-明亮流行 .pv-art i:nth-child(1){background:var(--a1);border-radius:50% 50% 50% 8%;transform:rotate(24deg);opacity:.9}
.fam-明亮流行 .pv-art i:nth-child(2){width:34%;height:34%;background:var(--a2);border-radius:4px;transform:rotate(-16deg);left:48%;top:14%;opacity:.8}
.fam-明亮流行 .pv-art i:nth-child(3){width:22%;height:22%;border:0;background:var(--a1);clip-path:polygon(50% 0,100% 100%,0 100%);right:6%;bottom:2%;transform:none;opacity:.75}
.fam-图解与设计 .pv-art::before{content:"";position:absolute;inset:0;background-image:linear-gradient(var(--fg) 1px,transparent 1px),linear-gradient(90deg,var(--fg) 1px,transparent 1px);background-size:18px 18px;opacity:.14}
.fam-图解与设计 .pv-art i:nth-child(1){background:transparent;border:1px solid var(--a1);border-radius:0;width:54%;height:54%;left:20%;top:20%;transform:rotate(45deg);opacity:.8}
.fam-图解与设计 .pv-art i:nth-child(2){width:72%;height:1px;left:2%;top:66%;transform:none;background:var(--a2);opacity:.7}
.fam-图解与设计 .pv-art i:nth-child(3){width:10%;height:10%;right:8%;bottom:8%;border:1px solid var(--a2);border-radius:50%;transform:none}
.fam-印刷与纸 .pv-art i:nth-child(1){border-radius:50%;background-image:radial-gradient(var(--a1) 1.4px,transparent 1.4px);background-size:7px 7px;background-color:transparent;opacity:.85}
.fam-印刷与纸 .pv-art i:nth-child(2){width:64%;height:1px;transform:rotate(-12deg);background:var(--a2);opacity:.8}
.fam-印刷与纸 .pv-art i:nth-child(3){width:30%;height:30%;border:1px solid var(--a2);background:transparent;transform:rotate(8deg);opacity:.5}
.fam-电影感 .pv-art i:nth-child(1){border-radius:0;width:100%;height:100%;left:0;top:0;background:radial-gradient(circle at 48% 38%,var(--a1),transparent 62%);opacity:.35}
.fam-电影感 .pv-art i:nth-child(2){width:100%;height:1px;left:0;top:50%;transform:none;background:var(--a2);opacity:.45}
.fam-电影感 .pv-art i:nth-child(3){width:1px;height:100%;right:34%;bottom:0;border:0;background:var(--a2);transform:none;opacity:.22}
.style-preview .pv-art i:nth-child(1),
.style-preview .pv-art i:nth-child(2),
.style-preview .pv-art i:nth-child(3){animation:pvDrift 9s ease-in-out infinite}
.style-preview .pv-art i:nth-child(2){animation-delay:-3s}
.style-preview .pv-art i:nth-child(3){animation-delay:-6s}
@keyframes pvDrift{0%,100%{translate:0 0}50%{translate:0 -5px}}

/* ---------- trend cards ---------- */
.tp{position:absolute;inset:0;overflow:hidden;font-family:var(--sans)}
.tp .mono{font-family:var(--mono)}
@keyframes spin{to{transform:rotate(360deg)}}
@keyframes spinRev{to{transform:rotate(-360deg)}}
@keyframes drawLine{0%{stroke-dashoffset:1}42%,82%{stroke-dashoffset:0}100%{stroke-dashoffset:0}}
@keyframes dashMove{to{stroke-dashoffset:-120}}
@keyframes bob{0%,100%{translate:0 0;rotate:0deg}50%{translate:0 -5px;rotate:1.5deg}}
@keyframes scan{0%{top:-4%}100%{top:104%}}
@keyframes gridMove{0%{background-position:0 0}100%{background-position:0 36px}}

/* hand-drawn */
.tp-hand{background:#f3ecdc;color:#23201c}
.tp-hand .paper{position:absolute;inset:0;background-image:radial-gradient(#c9bfa9 1px,transparent 1px);background-size:18px 18px;opacity:.5}
.tp-hand svg{position:absolute;inset:5% 4% 8%;width:92%;height:87%}
.tp-hand .sk-pencil{stroke-dasharray:1;stroke-dashoffset:1;animation:drawLine 7s ease-in-out infinite;opacity:.7}
.tp-hand .sk-ink{stroke-dasharray:1;stroke-dashoffset:1;animation:drawLine 7s ease-in-out infinite .8s;filter:drop-shadow(0 1px 0 rgba(0,0,0,.12))}
.tp-hand .sk-red{stroke-dasharray:1;stroke-dashoffset:1;animation:drawLine 7s ease-in-out infinite 2s}
.tp-hand .title{position:absolute;left:7%;top:11%;font:700 32px/1.1 "Kaiti SC","KaiTi","STKaiti",var(--serif);transform:rotate(-2deg);letter-spacing:.03em}
.tp-hand .title::after{content:"";position:absolute;left:0;right:8%;bottom:-7px;height:2px;background:#d7392b;transform:rotate(-1deg);opacity:.8}
.tp-hand .sub{position:absolute;left:7.5%;top:27%;font:9px/1.5 var(--mono);letter-spacing:.12em;color:#7a6f5e}
.tp-hand .pencil{position:absolute;right:11%;bottom:13%;width:62px;height:9px;background:#f2c14e;border-radius:2px;transform:rotate(-36deg);box-shadow:0 6px 12px rgba(0,0,0,.16);animation:bob 3.6s ease-in-out infinite}
.tp-hand .pencil::before{content:"";position:absolute;right:-11px;top:0;border-left:12px solid #d9b98a;border-top:5px solid transparent;border-bottom:4px solid transparent}
.tp-hand .pencil::after{content:"";position:absolute;right:-15px;top:3px;border-left:5px solid #23201c;border-top:2px solid transparent;border-bottom:2px solid transparent}
.tp-hand .fps{position:absolute;right:7%;top:9%;border:1px solid #23201c;padding:4px 6px;font:8px/1 var(--mono);letter-spacing:.1em;transform:rotate(4deg);opacity:.65}

/* isometric */
.tp-iso{background:linear-gradient(145deg,#eff4f8,#dbe6ee)}
.tp-iso svg{position:absolute;inset:0;width:100%;height:100%}
.tp-iso .iso-stack{animation:bob 6s ease-in-out infinite;transform-origin:50% 60%}
.tp-iso .route{stroke-dasharray:5 6;animation:dashMove 7s linear infinite}
.tp-iso .title{position:absolute;left:6%;top:8%;font:800 23px/1.1 var(--sans);color:#17324a;letter-spacing:.02em}
.tp-iso .sub{position:absolute;left:6.5%;top:20%;font:8px/1.4 var(--mono);letter-spacing:.14em;color:#5f7384}
.tp-iso .tag{position:absolute;right:6%;bottom:8%;border:1px solid #17324a;color:#17324a;padding:4px 6px;font:8px/1 var(--mono);letter-spacing:.1em;transform:rotate(-3deg)}

/* flat */
.tp-flat{background:#f4e9d8;color:#171512}
.tp-flat .dots{position:absolute;inset:0;background-image:radial-gradient(#171512 1px,transparent 1px);background-size:22px 22px;opacity:.12}
.tp-flat .circle{position:absolute;left:8%;top:16%;width:118px;height:118px;border-radius:50%;background:#2f6fed;animation:bob 7s ease-in-out infinite}
.tp-flat .square{position:absolute;right:11%;top:20%;width:84px;height:84px;background:#e94f37;transform:rotate(12deg);animation:bob 8s ease-in-out infinite -2s}
.tp-flat .tri{position:absolute;left:38%;bottom:10%;width:0;height:0;border-left:58px solid transparent;border-right:58px solid transparent;border-bottom:96px solid #f2c14e;animation:bob 6.4s ease-in-out infinite -4s}
.tp-flat .title{position:absolute;left:7%;bottom:9%;font:900 36px/1 var(--sans);letter-spacing:-.04em}
.tp-flat .tag{position:absolute;right:7%;top:8%;bottom:auto;font:8px/1 var(--mono);letter-spacing:.1em;color:#6c6250}

/* line */
.tp-line{background:#090b10;color:#dffcf7}
.tp-line svg{position:absolute;inset:4%;width:92%;height:92%}
.tp-line .path{fill:none;stroke:#6ff2dc;stroke-width:3;stroke-linecap:round;filter:drop-shadow(0 0 5px #6ff2dc);stroke-dasharray:1;stroke-dashoffset:1;animation:drawLine 6s ease-in-out infinite}
.tp-line .dot{fill:#fff;filter:drop-shadow(0 0 5px #6ff2dc)}
.tp-line .title{position:absolute;left:7%;top:9%;font:300 25px/1.1 var(--serif);letter-spacing:.3em;color:#dffcf7}
.tp-line .sub{position:absolute;left:7.5%;top:21%;font:8px/1.4 var(--mono);letter-spacing:.16em;color:#5f9b92}
.tp-line .cross{position:absolute;width:9px;height:9px;border:1px solid rgba(111,242,220,.55)}
.tp-line .c1{right:11%;top:14%}.tp-line .c2{left:20%;bottom:12%;width:5px;height:5px}
.tp-line .grain{position:absolute;inset:0;background-image:radial-gradient(rgba(111,242,220,.22) .6px,transparent .6px);background-size:14px 14px;opacity:.3}

/* 3d */
.tp-3d{background:radial-gradient(circle at 50% 38%,#262a30 0%,#111317 45%,#07080a 100%);color:#f4efe6}
.tp-3d .orb{position:absolute;left:50%;top:46%;width:116px;height:116px;transform:translate(-50%,-50%);border-radius:50%;
  background:radial-gradient(circle at 31% 26%,#f9ddb8 0%,#d39457 22%,#b87333 48%,#542a12 78%,#1b0e07 100%);
  box-shadow:inset -18px -22px 38px rgba(0,0,0,.62),inset 12px 10px 18px rgba(255,230,190,.18),0 28px 44px rgba(0,0,0,.55);
  animation:orb 6s ease-in-out infinite}
.tp-3d .orb i{position:absolute;left:24%;top:18%;width:22px;height:11px;border-radius:50%;background:rgba(255,255,255,.7);filter:blur(2.6px);transform:rotate(-24deg)}
.tp-3d .ring{position:absolute;left:50%;top:68%;width:186px;height:36px;transform:translate(-50%,-50%);border:1px solid rgba(184,115,51,.55);border-radius:50%;box-shadow:0 0 26px rgba(184,115,51,.22);animation:ringPulse 6s ease-in-out infinite}
.tp-3d .floor{position:absolute;left:50%;bottom:8%;width:250px;height:48px;transform:translateX(-50%);background:radial-gradient(ellipse,rgba(0,0,0,.8),transparent 68%)}
.tp-3d .label{position:absolute;left:6.5%;bottom:8%;font:800 27px/1 var(--sans);letter-spacing:.1em;background:linear-gradient(#fff,#e7c79d 55%,#b87333);-webkit-background-clip:text;background-clip:text;color:transparent}
.tp-3d .meta{position:absolute;right:6%;top:8%;font:8px/1.5 var(--mono);letter-spacing:.12em;color:#8e8678;text-align:right}
.tp-3d .dim{position:absolute;left:18%;bottom:26%;width:84px;height:1px;background:rgba(111,211,224,.65)}
.tp-3d .dim::before,.tp-3d .dim::after{content:"";position:absolute;top:-4px;width:1px;height:9px;background:rgba(111,211,224,.65)}
.tp-3d .dim::before{left:0}.tp-3d .dim::after{right:0}
.tp-3d .dim span{position:absolute;left:50%;top:-16px;transform:translateX(-50%);font:8px/1 var(--mono);color:#6fd3e0}
@keyframes orb{0%,100%{transform:translate(-50%,-50%) scale(1)}50%{transform:translate(-50%,-53%) scale(1.03)}}
@keyframes ringPulse{0%,100%{opacity:.55;scale:1}50%{opacity:.85;scale:1.04}}

/* morph */
.tp-morph{background:#0e1116;color:#f2efe6}
.tp-morph::before{content:"";position:absolute;inset:0;background:radial-gradient(circle at 50% 46%,rgba(90,209,200,.14),transparent 62%)}
.tp-morph .title{position:absolute;left:7%;top:9%;font:600 26px/1.1 var(--serif);letter-spacing:.03em}
.tp-morph .sub{position:absolute;right:7%;top:10%;font:8px/1.4 var(--mono);letter-spacing:.12em;color:#6b7a76;text-align:right}
.tp-morph .seq{position:absolute;left:50%;top:46%;transform:translate(-50%,-50%);display:flex;align-items:center;gap:6px}
.tp-morph .step{width:49px;display:flex;flex-direction:column;align-items:center;gap:7px}
.tp-morph .shape{width:40px;height:40px;position:relative;display:block;background:linear-gradient(135deg,#5ad1c8 0%,#7fc9bd 55%,#d95d4f 100%);box-shadow:0 0 26px rgba(90,209,200,.22);animation:morphPulse 5s ease-in-out infinite}
.tp-morph .s1{border-radius:50%}
.tp-morph .s2{border-radius:62% 38% 48% 52%/54% 46% 54% 46%;animation-delay:-1.2s}
.tp-morph .s2::after{content:"";position:absolute;left:30%;top:27%;width:9px;height:9px;border-radius:50%;background:rgba(14,17,22,.55);filter:blur(.4px)}
.tp-morph .s3{clip-path:polygon(12% 0,88% 0,62% 100%,38% 100%);border-radius:3px;background:linear-gradient(160deg,#7fc9bd,#d95d4f);animation-delay:-2.4s}
.tp-morph .s4{background:none;box-shadow:none;animation-delay:-3.6s}
.tp-morph .s4::before{content:"";position:absolute;left:50%;top:1px;width:15px;height:15px;transform:translateX(-50%);border-radius:50%;background:#f2efe6}
.tp-morph .s4::after{content:"";position:absolute;left:50%;bottom:1px;width:29px;height:22px;transform:translateX(-50%);border-radius:52% 52% 38% 38%;background:#f2efe6}
.tp-morph .step b{font:600 9px/1 var(--mono);color:#8d948f;letter-spacing:.12em}
.tp-morph .arrow{width:12px;height:1px;background:rgba(90,209,200,.36);position:relative;margin-bottom:16px}
.tp-morph .arrow::after{content:"";position:absolute;right:-1px;top:-2px;width:5px;height:5px;border-top:1px solid rgba(90,209,200,.56);border-right:1px solid rgba(90,209,200,.56);transform:rotate(45deg)}
@keyframes morphPulse{0%,100%{transform:translateY(0) scale(.92);opacity:.72}50%{transform:translateY(-3px) scale(1);opacity:1}}

/* sticker */
.tp-sticker{background:#f6f0e4;color:#1c1915}
.tp-sticker::before{content:"";position:absolute;inset:0;background-image:radial-gradient(#c9bca6 1.1px,transparent 1.1px);background-size:15px 15px;opacity:.55}
.tp-sticker .sheet{position:absolute;background:#fff;border:1px solid #ded3bf;box-shadow:0 10px 22px rgba(0,0,0,.13);padding:9px 13px;font:800 17px/1.1 var(--sans);animation:bob 6s ease-in-out infinite}
.tp-sticker .s1{left:8%;top:15%;transform:rotate(-7deg);color:#d9472b}
.tp-sticker .s2{right:9%;top:17%;transform:rotate(5deg);color:#1f6feb;font:900 22px/1 var(--mono);animation-delay:-2.5s}
.tp-sticker .s3{right:20%;bottom:28%;transform:rotate(-4deg);font:700 11px/1 var(--mono);letter-spacing:.08em;color:#1c1915;animation-delay:-4s}
.tp-sticker .title{position:absolute;left:7%;bottom:9%;font:900 36px/1 var(--sans);color:#111;letter-spacing:-.03em;transform:rotate(-2deg);
  text-shadow:3px 3px 0 #fff,-2px -2px 0 #fff,2px -2px 0 #fff,-2px 2px 0 #fff;z-index:2}
.tp-sticker .tape{position:absolute;width:72px;height:20px;background:rgba(242,193,78,.55);transform:rotate(-18deg)}
.tp-sticker .t1{left:14%;top:7%}.tp-sticker .t2{right:18%;bottom:26%;transform:rotate(12deg)}
.tp-sticker .arrow{position:absolute;right:12%;bottom:10%;font:8px/1.4 var(--mono);letter-spacing:.12em;color:#7a6f5e;text-align:right}

/* hud */
.tp-hud{background:#040a12;color:#aef7ff}
.tp-hud .grid{position:absolute;inset:0;background-image:linear-gradient(rgba(0,240,255,.09) 1px,transparent 1px),linear-gradient(90deg,rgba(0,240,255,.09) 1px,transparent 1px);background-size:30px 30px;
  mask-image:radial-gradient(circle at 50% 45%,#000 0,transparent 72%);-webkit-mask-image:radial-gradient(circle at 50% 45%,#000 0,transparent 72%)}
.tp-hud .ring{position:absolute;left:50%;top:45%;border-radius:50%;border:1px solid rgba(0,240,255,.4);transform:translate(-50%,-50%)}
.tp-hud .r1{width:148px;height:148px;border-style:dashed;animation:spin 20s linear infinite}
.tp-hud .r2{width:92px;height:92px;border-color:rgba(255,43,214,.55);animation:spinRev 13s linear infinite}
.tp-hud .ring::before,.tp-hud .ring::after{content:"";position:absolute;background:#00f0ff}
.tp-hud .ring::before{left:50%;top:-3px;width:1px;height:6px}
.tp-hud .ring::after{left:50%;bottom:-3px;width:1px;height:6px}
.tp-hud .cross{position:absolute;left:50%;top:45%;width:22px;height:22px;transform:translate(-50%,-50%);border:1px solid rgba(0,240,255,.75)}
.tp-hud .cross::before,.tp-hud .cross::after{content:"";position:absolute;background:#00f0ff}
.tp-hud .cross::before{left:50%;top:-7px;width:1px;height:36px}
.tp-hud .cross::after{top:50%;left:-7px;height:1px;width:36px}
.tp-hud .title{position:absolute;left:6%;top:8%;font:700 14px/1 var(--mono);letter-spacing:.2em;color:#fff;text-shadow:2px 0 rgba(255,43,214,.7),-2px 0 rgba(0,240,255,.7)}
.tp-hud .sub{position:absolute;left:6%;top:16%;font:8px/1.4 var(--mono);letter-spacing:.14em;color:#00f0ff}
.tp-hud .read{position:absolute;right:6%;bottom:9%;font:9px/1.5 var(--mono);letter-spacing:.1em;color:#8affc1;text-align:right}
.tp-hud .scan{position:absolute;left:0;right:0;height:2px;background:linear-gradient(90deg,transparent,#00f0ff,transparent);box-shadow:0 0 18px #00f0ff;animation:scan 4.4s linear infinite}
.tp-hud .tick{position:absolute;right:5%;top:22%;font:7px/1.8 var(--mono);color:#2c7c86;text-align:right;letter-spacing:.08em}

/* collage */
.tp-collage{background:#e8e0d0;color:#1d1a16}
.tp-collage::before{content:"";position:absolute;inset:0;background-image:radial-gradient(#1d1a16 1.2px,transparent 1.2px);background-size:6px 6px;opacity:.1}
.tp-collage .paper{position:absolute;background:#fbf5e6;border:1px solid rgba(0,0,0,.13);box-shadow:0 9px 18px rgba(0,0,0,.16);display:grid;place-items:center;animation:bob 7s ease-in-out infinite}
.tp-collage .p1{left:8%;top:15%;width:88px;height:76px;transform:rotate(-8deg);font:900 44px/1 var(--serif);color:#d63a2f}
.tp-collage .p2{left:35%;top:24%;width:104px;height:88px;transform:rotate(4deg);font:900 46px/1 "Kaiti SC","KaiTi",var(--serif);color:#1f4fa8;background:#f7efdc;animation-delay:-2.3s}
.tp-collage .p3{right:8%;top:12%;width:82px;height:92px;transform:rotate(8deg);font:900 40px/1 var(--sans);background:#f2c14e;animation-delay:-4.2s}
.tp-collage .circle{position:absolute;left:51%;top:39%;width:118px;height:118px;border-radius:50%;background:#d63a2f;opacity:.82;mix-blend-mode:multiply}
.tp-collage .title{position:absolute;left:7%;bottom:8%;padding:5px 9px;background:#fbf5e6;box-shadow:0 6px 14px rgba(0,0,0,.16);font:900 31px/1 var(--sans);letter-spacing:.01em;transform:rotate(-3deg);z-index:2}
.tp-collage .tape{position:absolute;width:64px;height:17px;background:rgba(120,100,70,.28);transform:rotate(-20deg)}
.tp-collage .t1{left:16%;top:6%}.tp-collage .t2{right:15%;bottom:24%;transform:rotate(14deg)}

/* glass */
.tp-glass{background:linear-gradient(135deg,#0a1530 0%,#2a1440 55%,#061a2c 100%);color:#f4f7ff}
.tp-glass .blob{position:absolute;border-radius:50%;filter:blur(26px);opacity:.72;animation:bob 9s ease-in-out infinite}
.tp-glass .b1{left:4%;top:8%;width:160px;height:160px;background:#7b5cff}
.tp-glass .b2{right:2%;top:22%;width:145px;height:145px;background:#2ee6d6;animation-delay:-3s}
.tp-glass .b3{left:38%;bottom:-8%;width:130px;height:130px;background:#ff5eae;animation-delay:-5.5s}
.tp-glass .glasscard{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:58%;padding:16px 17px;border-radius:13px;background:rgba(255,255,255,.09);border:1px solid rgba(255,255,255,.25);
  backdrop-filter:blur(16px);-webkit-backdrop-filter:blur(16px);box-shadow:0 22px 50px rgba(0,0,0,.38),inset 0 1px rgba(255,255,255,.2);animation:glassFloat 7s ease-in-out infinite}
.tp-glass .kicker{font:8px/1 var(--mono);letter-spacing:.2em;color:rgba(255,255,255,.55)}
.tp-glass .title{font:700 24px/1.15 var(--sans);margin:8px 0 9px}
.tp-glass .line{height:1px;background:linear-gradient(90deg,rgba(255,255,255,.7),transparent);margin-bottom:8px}
.tp-glass .meta{font:8px/1.4 var(--mono);letter-spacing:.1em;color:rgba(255,255,255,.55)}
.tp-glass .orbit{position:absolute;left:50%;top:50%;width:290px;height:150px;transform:translate(-50%,-50%) rotate(-16deg);border:1px solid rgba(255,255,255,.13);border-radius:50%}
@keyframes glassFloat{0%,100%{transform:translate(-50%,-50%)}50%{transform:translate(-50%,-53%)}}

/* bauhaus */
.tp-bauhaus{background:#f2eee4;color:#111}
.tp-bauhaus .grid{position:absolute;inset:0;background-image:linear-gradient(rgba(0,0,0,.12) 1px,transparent 1px),linear-gradient(90deg,rgba(0,0,0,.12) 1px,transparent 1px);background-size:24px 24px}
.tp-bauhaus .circle{position:absolute;left:7%;top:17%;width:92px;height:92px;border-radius:50%;background:#d7261e;animation:bob 8s ease-in-out infinite}
.tp-bauhaus .square{position:absolute;right:12%;top:14%;width:78px;height:78px;background:#1f4fa8;transform:rotate(7deg);animation:bob 7s ease-in-out infinite -2s}
.tp-bauhaus .tri{position:absolute;right:24%;bottom:8%;width:0;height:0;border-left:48px solid transparent;border-right:48px solid transparent;border-bottom:82px solid #f2c14e;animation:bob 6.4s ease-in-out infinite -4s}
.tp-bauhaus .bar{position:absolute;left:7%;bottom:22%;width:31%;height:9px;background:#111}
.tp-bauhaus .title{position:absolute;left:6.5%;top:7%;font:900 31px/1 var(--sans);letter-spacing:-.05em}
.tp-bauhaus .sub{position:absolute;left:7%;bottom:10%;font:8px/1.4 var(--mono);letter-spacing:.12em;color:#5d574d}
.tp-bauhaus .year{position:absolute;right:6%;bottom:9%;font:8px/1 var(--mono);letter-spacing:.1em;color:#5d574d}

/* synthwave */
.tp-synth{background:linear-gradient(#150a2d 0%,#38134f 44%,#ff6b6b 76%,#ffd166 100%);color:#fff}
.tp-synth .sun{position:absolute;left:50%;top:28%;width:142px;height:142px;transform:translateX(-50%);border-radius:50%;
  background:linear-gradient(#ffe9a8,#ffad5e 42%,#ff6b9d 78%,#ff3d81);
  -webkit-mask-image:repeating-linear-gradient(to bottom,#000 0 8px,transparent 8px 13px);mask-image:repeating-linear-gradient(to bottom,#000 0 8px,transparent 8px 13px);
  filter:drop-shadow(0 0 24px rgba(255,107,157,.7));animation:sunRise 8s ease-in-out infinite}
.tp-synth .grid{position:absolute;left:-20%;right:-20%;bottom:-8%;height:46%;background-image:linear-gradient(rgba(255,43,214,.8) 1px,transparent 1px),linear-gradient(90deg,rgba(255,43,214,.8) 1px,transparent 1px);background-size:38px 38px;
  transform:perspective(160px) rotateX(62deg);transform-origin:bottom;animation:gridMove 5s linear infinite}
.tp-synth .horizon{position:absolute;left:0;right:0;bottom:43%;height:2px;background:#ffd166;box-shadow:0 0 24px #ff6b9d}
.tp-synth .title{position:absolute;left:6%;top:9%;font:900 29px/1 var(--sans);letter-spacing:.09em;
  background:linear-gradient(#fff 0%,#ffd166 50%,#ff6b9d 100%);-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(2px 0 rgba(0,240,255,.65))}
.tp-synth .sub{position:absolute;left:6.5%;top:21%;font:8px/1 var(--mono);letter-spacing:.22em;color:#ffd166}
.tp-synth .stars{position:absolute;inset:0;background-image:radial-gradient(#fff 1px,transparent 1px);background-size:52px 43px;opacity:.35;mask-image:linear-gradient(#000,transparent 55%);-webkit-mask-image:linear-gradient(#000,transparent 55%)}
@keyframes sunRise{0%,100%{translate:0 0}50%{translate:0 -6px}}

/* ---------- detail ---------- */
.backdrop{position:fixed;inset:0;z-index:70;background:rgba(0,0,0,.62);backdrop-filter:blur(2px);opacity:0;pointer-events:none;transition:opacity .25s}
.backdrop.open{opacity:1;pointer-events:auto}
.detail{position:fixed;top:0;right:0;bottom:0;z-index:80;width:min(540px,100vw);background:#0c0c0e;border-left:1px solid #312c23;transform:translateX(102%);transition:transform .34s cubic-bezier(.2,.75,.2,1);overflow-y:auto;box-shadow:-30px 0 80px rgba(0,0,0,.55)}
.detail.open{transform:none}
.detail-inner{padding:26px 28px 64px}
.detail-close{position:sticky;top:0;margin-left:auto;display:grid;place-items:center;width:34px;height:34px;border:1px solid #3a342b;background:#0c0c0e;color:#c9a45c;cursor:pointer;z-index:2}
.detail-close:hover{border-color:var(--gold);background:#17140e}
.detail .preview{margin:10px 0 22px;border:1px solid #2b2720;aspect-ratio:16/9}
.detail .preview .pv-name,.detail .preview .title{font-size:clamp(22px,4vw,32px)}
.detail .preview .tp .title,.detail .preview .tp .label{font-size:clamp(20px,4vw,28px)}
.d-kicker{font:9px/1.4 var(--mono);letter-spacing:.2em;color:var(--gold);text-transform:uppercase}
.detail h2{margin:10px 0 4px;font:600 34px/1.2 var(--serif);color:#f3ebdb}
.d-en{font:9px/1.4 var(--mono);letter-spacing:.2em;color:#7f7768;text-transform:uppercase}
.d-badges{display:flex;gap:6px;flex-wrap:wrap;margin:13px 0 15px}
.d-one{color:#c6bca9;font-size:14px;line-height:1.9;margin:0 0 18px}
.swatches{display:flex;gap:7px;flex-wrap:wrap;margin:0 0 20px}
.sw{display:flex;align-items:center;gap:6px;border:1px solid #2e2a23;padding:5px 7px;font:8px/1 var(--mono);color:#8d8576;letter-spacing:.04em}
.sw i{display:block;width:13px;height:13px;border:1px solid rgba(255,255,255,.16)}
.d-row{display:grid;grid-template-columns:72px 1fr;gap:12px;padding:10px 0;border-top:1px solid rgba(255,255,255,.06);font-size:12px;line-height:1.8}
.d-row b{font:9px/1.6 var(--mono);letter-spacing:.12em;color:#7f7768;font-weight:400}
.d-row p{margin:0;color:#c1b7a5}
.d-warn{margin:16px 0;padding:12px 14px;border-left:2px solid var(--red);background:rgba(168,50,42,.09);color:#d9a89f;font-size:12px;line-height:1.8}
.d-warn b{display:block;margin-bottom:4px;font:9px/1 var(--mono);letter-spacing:.16em;color:#d98b82}
.d-note{margin:14px 0;padding:12px 14px;border-left:2px solid var(--gold);background:rgba(201,164,92,.07);color:#bdb29d;font-size:12px;line-height:1.8}
.d-actions{display:flex;gap:8px;flex-wrap:wrap;margin:20px 0 8px}
.d-actions button,.d-actions a{display:inline-flex;align-items:center;gap:7px;border:1px solid #3a342b;background:transparent;color:#cfc4ae;padding:9px 12px;font-size:11px;cursor:pointer;transition:.2s}
.d-actions button:hover,.d-actions a:hover{border-color:var(--gold);color:var(--paper)}
.d-actions .main{background:var(--gold);border-color:var(--gold);color:#100d07;font-weight:700}
.d-actions .main:hover{background:var(--gold2);border-color:var(--gold2);color:#100d07}
.d-source{margin-top:16px;font:9px/1.7 var(--mono);color:#6f685b}
.d-source a{color:#a99772;border-bottom:1px solid #4a4236}
.d-source a:hover{color:var(--gold2)}
.d-links{display:grid;gap:7px;margin-top:8px}
.d-links a{font:10px/1.5 var(--mono);color:#a99772}
.d-links a:hover{color:var(--gold2)}

/* ---------- footer ---------- */
.footer{margin-top:54px;border-top:1px solid var(--line);padding:26px 0 58px;display:flex;justify-content:space-between;gap:28px;color:#6f685b;font-size:11px;line-height:1.8}
.footer p{margin:0;max-width:760px}
.footer .mark{font:600 12px/1.5 var(--serif);color:#a99772;white-space:nowrap}

/* ---------- still shot / motion ---------- */
@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
html.still *{animation-play-state:paused!important;animation-delay:-2s!important}

/* ---------- responsive ---------- */
@media (max-width:980px){
  .hero-grid{grid-template-columns:1fr;gap:34px}
  .hero{padding-top:52px}
  .family-panel{max-width:620px}
  .section-head{display:block}
  .section-head p{text-align:left;margin-top:10px}
}
@media (max-width:620px){
  .wrap{padding:0 20px}
  .toolbar-inner{padding:10px 20px}
  .count{display:none}
  .grid{grid-template-columns:1fr}
  .footer{display:block}
  .footer .mark{margin-top:12px}
  .detail-inner{padding:20px 20px 56px}
}
"""


TREND_PREVIEWS = {
    "handdrawn": """
<div class="tp tp-hand">
  <div class="paper"></div>
  <svg viewBox="0 0 480 270" fill="none" aria-hidden="true">
    <path class="sk-pencil" pathLength="1" d="M62 194 C 118 86, 172 224, 232 128 S 346 58, 416 140" stroke="#b9b2a6" stroke-width="7" stroke-linecap="round"/>
    <path class="sk-ink" pathLength="1" d="M60 192 C 116 84, 170 222, 230 126 S 344 56, 414 138" stroke="#23201c" stroke-width="3.2" stroke-linecap="round"/>
    <path class="sk-red" pathLength="1" d="M74 220 C 148 204, 318 204, 402 218" stroke="#d7392b" stroke-width="2.4" stroke-linecap="round"/>
  </svg>
  <div class="title">逐帧手绘</div>
  <div class="sub">铅笔稿 → 墨线 → 马克笔<br>12 fps · 手带着镜头走</div>
  <div class="pencil"></div>
  <div class="fps">12 FPS</div>
</div>
""",
    "isometric": """
<div class="tp tp-iso">
  <svg viewBox="0 0 480 270" aria-hidden="true">
    <defs>
      <pattern id="isoGrid" width="34" height="19" patternUnits="userSpaceOnUse">
        <path d="M0 9.5 L17 0 L34 9.5 L17 19Z" fill="none" stroke="#8fa6b8" stroke-opacity=".2" stroke-width="1"/>
      </pattern>
    </defs>
    <rect width="480" height="270" fill="url(#isoGrid)"/>
    <path class="route" d="M66 214 L146 174 L206 190 L292 128 L370 144 L416 92" fill="none" stroke="#ff7a1a" stroke-width="2"/>
    <g fill="#ff7a1a"><circle cx="66" cy="214" r="3"/><circle cx="206" cy="190" r="3"/><circle cx="292" cy="128" r="3"/><circle cx="416" cy="92" r="3"/></g>
    <g class="iso-stack">
      <g transform="translate(154 184) scale(.62)">
        <polygon points="0,-54 74,-18 0,18 -74,-18" fill="#ffffff"/>
        <polygon points="-74,-18 0,18 0,72 -74,36" fill="#c7d6e2"/>
        <polygon points="74,-18 0,18 0,72 74,36" fill="#a9bfd0"/>
      </g>
      <g transform="translate(246 140)">
        <polygon points="0,-54 74,-18 0,18 -74,-18" fill="#ffffff"/>
        <polygon points="-74,-18 0,18 0,72 -74,36" fill="#d4e1eb"/>
        <polygon points="74,-18 0,18 0,72 74,36" fill="#b4c7d6"/>
        <polygon points="0,-54 74,-18 0,18" fill="#eef6fb" opacity=".75"/>
      </g>
      <g transform="translate(352 96) scale(.5)">
        <polygon points="0,-54 74,-18 0,18 -74,-18" fill="#ffffff"/>
        <polygon points="-74,-18 0,18 0,72 -74,36" fill="#c7d6e2"/>
        <polygon points="74,-18 0,18 0,72 74,36" fill="#a9bfd0"/>
      </g>
    </g>
    <g fill="#17324a" font-family="Consolas,monospace" font-size="8" letter-spacing="1">
      <text x="66" y="232">A1</text><text x="284" y="146">B4</text><text x="404" y="110">C2</text>
    </g>
  </svg>
  <div class="title">等轴 2.5D</div>
  <div class="sub">45° · 剖面 · 路线</div>
  <div class="tag">ISO / CUTAWAY</div>
</div>
""",
    "flat": """
<div class="tp tp-flat">
  <div class="dots"></div>
  <div class="circle"></div>
  <div class="square"></div>
  <div class="tri"></div>
  <div class="title">扁平矢量</div>
  <div class="tag">NO GRADIENT · NO SHADOW</div>
</div>
""",
    "line": """
<div class="tp tp-line">
  <div class="grain"></div>
  <svg viewBox="0 0 480 270" fill="none" aria-hidden="true">
    <path id="lnPath" class="path" pathLength="1" d="M40 206 C 100 54, 170 236, 246 114 S 372 34, 446 166"/>
    <circle class="dot" r="3.5">
      <animateMotion dur="6s" repeatCount="indefinite" rotate="auto">
        <mpath href="#lnPath"/>
      </animateMotion>
    </circle>
  </svg>
  <div class="title">线条动画</div>
  <div class="sub">一笔画完 · 发光描边<br>1 px 也能成为主角</div>
  <div class="cross c1"></div><div class="cross c2"></div>
</div>
""",
    "render3d": """
<div class="tp tp-3d">
  <div class="meta">35mm · f/2.8<br>TURNTABLE / 20°</div>
  <div class="floor"></div>
  <div class="ring"></div>
  <div class="orb"><i></i></div>
  <div class="dim"><span>20°</span></div>
  <div class="label">RENDER 3D</div>
</div>
""",
    "morph": """
<div class="tp tp-morph">
  <div class="title">形变动画</div>
  <div class="sub">ONE SHAPE<br>BECOMES THE ARGUMENT</div>
  <div class="seq">
    <div class="step"><i class="shape s1"></i><b>圆</b></div>
    <span class="arrow"></span>
    <div class="step"><i class="shape s2"></i><b>细胞</b></div>
    <span class="arrow"></span>
    <div class="step"><i class="shape s3"></i><b>漏斗</b></div>
    <span class="arrow"></span>
    <div class="step"><i class="shape s4"></i><b>人形</b></div>
  </div>
</div>
""",
    "sticker": """
<div class="tp tp-sticker">
  <div class="sheet s1">冷知识</div>
  <div class="sheet s2">1/3</div>
  <div class="sheet s3">WHY?</div>
  <div class="tape t1"></div><div class="tape t2"></div>
  <div class="title">贴纸风科普</div>
  <div class="arrow">白边 + 投影 + 手写标注<br>像贴满冰箱的笔记</div>
</div>
""",
    "hud": """
<div class="tp tp-hud">
  <div class="grid"></div>
  <div class="ring r1"></div>
  <div class="ring r2"></div>
  <div class="cross"></div>
  <div class="title">SCIENCE // 03</div>
  <div class="sub">TARGET LOCKED · ANALYZING</div>
  <div class="read">Δ 0.042<br>CONF 98.2%</div>
  <div class="tick">X 128.04<br>Y 064.11<br>Z 009.72</div>
  <div class="scan"></div>
</div>
""",
    "collage": """
<div class="tp tp-collage">
  <div class="paper p1">为</div>
  <div class="paper p2">什</div>
  <div class="paper p3">么</div>
  <div class="circle"></div>
  <div class="tape t1"></div><div class="tape t2"></div>
  <div class="title">拼贴剪报</div>
</div>
""",
    "glass": """
<div class="tp tp-glass">
  <div class="blob b1"></div><div class="blob b2"></div><div class="blob b3"></div>
  <div class="orbit"></div>
  <div class="glasscard">
    <div class="kicker">SIGNAL / 01</div>
    <div class="title">玻璃拟态</div>
    <div class="line"></div>
    <div class="meta">BLUR 26PX · WHITE 9%</div>
  </div>
</div>
""",
    "bauhaus": """
<div class="tp tp-bauhaus">
  <div class="grid"></div>
  <div class="circle"></div>
  <div class="square"></div>
  <div class="tri"></div>
  <div class="bar"></div>
  <div class="title">BAUHAUS</div>
  <div class="sub">形式追随功能 · 少即是多</div>
  <div class="year">1919—1933</div>
</div>
""",
    "synthwave": """
<div class="tp tp-synth">
  <div class="stars"></div>
  <div class="sun"></div>
  <div class="horizon"></div>
  <div class="grid"></div>
  <div class="title">SYNTHWAVE</div>
  <div class="sub">1984 / NIGHT DRIVE</div>
</div>
""",
}


JS = r"""
const STYLES = __STYLES__;
const TRENDS = __TRENDS__;
const FAMILIES = __FAMILIES__;
const styleByKey = Object.fromEntries(STYLES.map(s => [s.key, s]));
const trendByKey = Object.fromEntries(TRENDS.map(t => [t.key, t]));

const cards = [...document.querySelectorAll('.card')];
const chips = [...document.querySelectorAll('.chip')];
const search = document.getElementById('search');
const famSel = document.getElementById('fam');
const countEl = document.getElementById('count');
const trendSection = document.getElementById('trends');
const librarySection = document.getElementById('library');
const detail = document.getElementById('detail');
const backdrop = document.getElementById('backdrop');
const detailInner = detail.querySelector('.detail-inner');

let filter = 'all', fam = 'all', q = '';
let lastFocus = null;

function applyFilters(){
  let styleN = 0, trendN = 0;
  cards.forEach(c => {
    const isTrend = c.dataset.kind === 'trend';
    let ok = true;
    if(filter === 'trend') ok = isTrend;
    else if(filter === 'featured') ok = !isTrend && c.dataset.featured === '1';
    else if(filter === 'exec') ok = !isTrend && c.dataset.exec === '1';
    else if(filter === 'new') ok = !isTrend && c.dataset.local === '1';
    else if(filter === 'enh') ok = !isTrend && c.dataset.enh === '1';
    if(fam !== 'all') ok = ok && !isTrend && c.dataset.fam === fam;
    if(q) ok = ok && (c.dataset.search || '').includes(q);
    c.hidden = !ok;
    if(ok) isTrend ? trendN++ : styleN++;
  });
  trendSection.hidden = trendN === 0;
  librarySection.hidden = styleN === 0;
  countEl.textContent = styleN + ' 款风格 · ' + trendN + ' 个趋势';
}

chips.forEach(ch => ch.addEventListener('click', () => {
  chips.forEach(x => x.classList.remove('active'));
  ch.classList.add('active');
  filter = ch.dataset.filter;
  applyFilters();
}));
search.addEventListener('input', () => { q = search.value.trim().toLowerCase(); applyFilters(); });
famSel.addEventListener('change', () => { fam = famSel.value; applyFilters(); });

function badgeHtml(b){
  return `<span class="badge ${b.cls}">${b.text}</span>`;
}
function escaped(s){ return String(s == null ? '' : s).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c])); }

function openDetail(key, kind){
  const d = kind === 'trend' ? trendByKey[key] : styleByKey[key];
  if(!d) return;
  lastFocus = document.activeElement;
  const card = document.querySelector(`.card[data-kind="${kind}"][data-key="${CSS.escape(key)}"]`);
  const preview = card ? card.querySelector('.preview').cloneNode(true) : document.createElement('div');
  preview.className = preview.className.replace('preview','preview');
  const badges = (d.badges || []).map(badgeHtml).join('');
  const sw = (d.palette || []).map(c => `<span class="sw"><i style="background:${escaped(c)}"></i>${escaped(c)}</span>`).join('');
  const rows = [
    ['适合', d.fit],
    ['字体', d.font],
    ['动态', d.motion],
    ['标志镜头', d.signature],
  ].filter(r => r[1]).map(r => `<div class="d-row"><b>${escaped(r[0])}</b><p>${escaped(r[1])}</p></div>`).join('');
  const warn = d.cannot ? `<div class="d-warn"><b>不能改</b>${escaped(d.cannot)}</div>` : '';
  const note = d.note ? `<div class="d-note">${d.note}</div>` : '';
  const mainCopy = kind === 'trend' ? d.key : d.key;
  const styleLink = kind === 'trend' ? d.base_style_path : d.style_path;
  const upstream = d.source_url ? `<a href="${escaped(d.source_url)}" target="_blank" rel="noopener">上游风格图（外链）</a>` : '';
  const baseBtn = kind === 'trend' ? `<button data-goto="${escaped(d.maps_to)}">看底层风格 →</button>` : '';
  const sourceNote = kind === 'trend'
    ? `剪映趋势是别名层，不复制 12 套新皮；底层规格是 <b>${escaped(d.base_name)}</b>。`
    : (d.house ? '本 skill 自带风格，带可执行主题；无上游样片。' : (d.local ? '本 skill 新增规格；暂无上游样片。' : '上游 44 套的 still.jpg / 样片是作者演示素材，不在本仓库分发，这里只给外链。'));

  detailInner.innerHTML = `
    <button class="detail-close" aria-label="关闭">✕</button>
    <div class="d-kicker">${kind === 'trend' ? 'JIANYING TREND · 剪映热门' : 'STYLE SPEC · 风格规格'}</div>
    <div class="preview-slot"></div>
    <h2>${escaped(kind === 'trend' ? d.label : d.name)}</h2>
    <div class="d-en">${escaped(kind === 'trend' ? (d.en || d.key) : d.en)}</div>
    <div class="d-badges">${badges}</div>
    <p class="d-one">${escaped(d.one)}</p>
    ${sw ? `<div class="swatches">${sw}</div>` : ''}
    ${rows}
    ${warn}
    ${note}
    <div class="d-actions">
      <button class="main" data-copy="python scripts/apply_style.py ${escaped(mainCopy)}">复制应用命令</button>
      <a href="${escaped(styleLink)}" target="_blank" rel="noopener">读 STYLE.md</a>
      ${baseBtn}
    </div>
    <div class="d-source">${sourceNote}</div>
    <div class="d-links">
      ${upstream}
      <a href="${escaped(styleLink)}" target="_blank" rel="noopener">${escaped(styleLink)}</a>
    </div>`;
  const slot = detailInner.querySelector('.preview-slot');
  slot.replaceWith(preview);
  detail.classList.add('open');
  backdrop.classList.add('open');
  detail.scrollTop = 0;
  document.body.style.overflow = 'hidden';
  detail.querySelector('.detail-close').addEventListener('click', closeDetail);
  detail.querySelectorAll('[data-copy]').forEach(b => b.addEventListener('click', () => copyText(b)));
  detail.querySelectorAll('[data-goto]').forEach(b => b.addEventListener('click', () => {
    closeDetail();
    const target = document.querySelector(`.card[data-kind="style"][data-key="${CSS.escape(b.dataset.goto)}"]`);
    if(target){ target.hidden = false; target.scrollIntoView({behavior:'smooth',block:'center'}); setTimeout(() => target.focus(), 500); }
  }));
  setTimeout(() => detail.querySelector('.detail-close').focus(), 50);
}

function closeDetail(){
  detail.classList.remove('open');
  backdrop.classList.remove('open');
  document.body.style.overflow = '';
  if(lastFocus) lastFocus.focus();
}

async function copyText(btn){
  const text = btn.dataset.copy;
  try {
    await navigator.clipboard.writeText(text);
    const old = btn.textContent;
    btn.textContent = '已复制 ✓';
    setTimeout(() => btn.textContent = old, 1600);
  } catch(e) {
    const ta = document.createElement('textarea');
    ta.value = text; document.body.appendChild(ta); ta.select();
    try { document.execCommand('copy'); btn.textContent = '已复制 ✓'; } catch(_) {}
    ta.remove();
  }
}

cards.forEach(c => {
  c.addEventListener('click', () => openDetail(c.dataset.key, c.dataset.kind));
  c.addEventListener('keydown', e => { if(e.key === 'Enter' || e.key === ' '){ e.preventDefault(); openDetail(c.dataset.key, c.dataset.kind); } });
});
backdrop.addEventListener('click', closeDetail);
document.addEventListener('keydown', e => { if(e.key === 'Escape') closeDetail(); });
applyFilters();
"""