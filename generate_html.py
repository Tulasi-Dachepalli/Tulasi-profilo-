import os
import base64

profile_img_path = r"c:/Users/91939/New folder/profile.jpg"
if os.path.exists(profile_img_path):
    with open(profile_img_path, "rb") as f:
        img_b64 = base64.b64encode(f.read()).decode("utf-8")
else:
    img_b64 = ""

html_content = f"""<!DOCTYPE html>
<html lang="en" data-theme="dark">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>Tulasi Dachepalli — Data Analyst & AI Copilot Developer</title>
<meta name="description" content="Portfolio of Tulasi Dachepalli — Data Analyst based in Hyderabad. Specializing in Python, SQL, Power BI, Looker Studio, and AI Data Analyst Bots." />
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Poppins:wght@400;500;600;700;800&display=swap" rel="stylesheet" />
<style>
/* ============ DESIGN TOKENS ============ */
:root{{
  --font-head:'Poppins',sans-serif;
  --font-body:'Inter',sans-serif;
  --accent:#8b7cf8;
  --accent-2:#22d3ee;
  --accent-3:#f59e0b;
  --success:#34d399;
  --grad:linear-gradient(135deg,var(--accent),var(--accent-2));
  --grad-bot:linear-gradient(135deg, #a855f7, #ec4899);
  --radius:18px;
  --max-w:1120px;
  --ease:cubic-bezier(.22,.61,.36,1);
}}
[data-theme="dark"]{{
  --bg:#0b0d12;
  --bg-soft:#0f1219;
  --card:#131722;
  --card-2:#181d2b;
  --border:rgba(255,255,255,.08);
  --border-strong:rgba(255,255,255,.14);
  --text:#eef0f6;
  --text-soft:#a7adbe;
  --text-faint:#6b7183;
  --chip:#1a2030;
  --glow:rgba(139,124,248,.28);
  --glow-bot:rgba(168,85,247,.3);
  --nav-bg:rgba(11,13,18,.75);
  --shadow:0 20px 50px rgba(0,0,0,.45);
  --icon-well:rgba(255,255,255,.06);
}}
[data-theme="light"]{{
  --bg:#f6f7fb;
  --bg-soft:#eef0f7;
  --card:#ffffff;
  --card-2:#f4f5fa;
  --border:rgba(15,18,30,.09);
  --border-strong:rgba(15,18,30,.16);
  --text:#141824;
  --text-soft:#4b5163;
  --text-faint:#8a90a3;
  --chip:#eceef7;
  --glow:rgba(139,124,248,.20);
  --glow-bot:rgba(168,85,247,.2);
  --nav-bg:rgba(246,247,251,.85);
  --shadow:0 20px 45px rgba(30,34,60,.12);
  --icon-well:rgba(20,24,36,.05);
}}
*{{margin:0;padding:0;box-sizing:border-box}}
html{{scroll-behavior:smooth}}
body{{
  font-family:var(--font-body);
  background:var(--bg);
  color:var(--text);
  line-height:1.65;
  overflow-x:hidden;
  transition:background .5s var(--ease),color .5s var(--ease);
}}
::selection{{background:var(--accent);color:#fff}}

/* ambient background */
.aurora{{position:fixed;inset:0;z-index:-2;overflow:hidden;pointer-events:none}}
.aurora span{{position:absolute;border-radius:50%;filter:blur(110px);opacity:.5;animation:drift 22s var(--ease) infinite alternate}}
.aurora span:nth-child(1){{width:520px;height:520px;background:var(--glow);top:-160px;left:-120px}}
.aurora span:nth-child(2){{width:420px;height:420px;background:rgba(34,211,238,.14);top:30%;right:-140px;animation-delay:-8s}}
.aurora span:nth-child(3){{width:460px;height:460px;background:rgba(245,158,11,.10);bottom:-180px;left:32%;animation-delay:-15s}}
@keyframes drift{{from{{transform:translate(0,0) scale(1)}}to{{transform:translate(60px,-50px) scale(1.15)}}}}
.grid-bg{{position:fixed;inset:0;z-index:-1;pointer-events:none;
  background-image:linear-gradient(var(--border) 1px,transparent 1px),linear-gradient(90deg,var(--border) 1px,transparent 1px);
  background-size:56px 56px;
  mask-image:radial-gradient(ellipse 90% 60% at 50% 0%,black 10%,transparent 70%);
  -webkit-mask-image:radial-gradient(ellipse 90% 60% at 50% 0%,black 10%,transparent 70%);
}}

.wrap{{max-width:var(--max-w);margin:0 auto;padding:0 28px}}

/* ============ NAV ============ */
nav{{position:fixed;top:0;left:0;right:0;z-index:100;transition:all .4s var(--ease)}}
nav .bar{{display:flex;align-items:center;justify-content:space-between;padding:18px 28px;max-width:var(--max-w);margin:0 auto}}
nav.scrolled{{background:var(--nav-bg);backdrop-filter:blur(18px);-webkit-backdrop-filter:blur(18px);border-bottom:1px solid var(--border)}}
nav.scrolled .bar{{padding:12px 28px}}
.logo{{font-family:var(--font-head);font-weight:800;font-size:1.25rem;text-decoration:none;color:var(--text);letter-spacing:-.02em}}
.logo em{{font-style:normal;background:var(--grad);-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent}}
.nav-links{{display:flex;align-items:center;gap:6px;list-style:none}}
.nav-links a{{color:var(--text-soft);text-decoration:none;font-size:.9rem;font-weight:500;padding:8px 14px;border-radius:10px;transition:all .25s var(--ease)}}
.nav-links a:hover{{color:var(--text);background:var(--chip)}}
.nav-cta{{display:flex;align-items:center;gap:12px}}
.theme-btn{{width:40px;height:40px;border-radius:12px;border:1px solid var(--border-strong);background:var(--card);color:var(--text);cursor:pointer;display:grid;place-items:center;font-size:1.05rem;transition:all .3s var(--ease)}}
.theme-btn:hover{{transform:rotate(20deg) scale(1.06);border-color:var(--accent)}}
.burger{{display:none;width:40px;height:40px;border-radius:12px;border:1px solid var(--border-strong);background:var(--card);color:var(--text);cursor:pointer;font-size:1.1rem}}

/* ============ HERO ============ */
.hero{{min-height:100vh;display:flex;align-items:center;padding:130px 0 80px;position:relative}}
.hero-grid{{display:grid;grid-template-columns:1.15fr .85fr;gap:56px;align-items:center}}
.badge{{display:inline-flex;align-items:center;gap:99px;padding:8px 16px;border-radius:999px;background:var(--chip);border:1px solid var(--border-strong);font-size:.82rem;font-weight:600;color:var(--text-soft);margin-bottom:26px}}
.badge .dot{{width:9px;height:9px;border-radius:50%;background:var(--success);position:relative}}
.badge .dot::after{{content:'';position:absolute;inset:-4px;border-radius:50%;border:2px solid var(--success);opacity:.6;animation:pulse 1.8s ease-out infinite}}
@keyframes pulse{{from{{transform:scale(.5);opacity:.8}}to{{transform:scale(1.5);opacity:0}}}}
.hero h1{{font-family:var(--font-head);font-size:clamp(2.6rem,5.4vw,4.2rem);font-weight:800;line-height:1.08;letter-spacing:-.03em;margin-bottom:18px}}
.hero h1 .grad{{background:var(--grad);-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent}}
.roles{{font-family:var(--font-head);font-size:clamp(1.05rem,2vw,1.35rem);font-weight:600;color:var(--text-soft);height:2em;margin-bottom:20px;display:flex;align-items:center;gap:10px}}
.roles .caret{{width:3px;height:1.25em;background:var(--accent);animation:blink 1s step-end infinite;border-radius:2px}}
@keyframes blink{{50%{{opacity:0}}}}
.hero p.lede{{color:var(--text-soft);font-size:1.02rem;max-width:540px;margin-bottom:34px}}
.cta-row{{display:flex;gap:14px;flex-wrap:wrap;margin-bottom:46px}}
.btn{{display:inline-flex;align-items:center;gap:9px;padding:13px 26px;border-radius:14px;font-weight:600;font-size:.95rem;text-decoration:none;transition:all .3s var(--ease);border:1px solid transparent;cursor:pointer;font-family:var(--font-body)}}
.btn-primary{{background:var(--grad);color:#fff;box-shadow:0 8px 26px var(--glow)}}
.btn-primary:hover{{transform:translateY(-3px);box-shadow:0 14px 34px var(--glow)}}
.btn-bot{{background:var(--grad-bot);color:#fff;box-shadow:0 8px 26px var(--glow-bot)}}
.btn-bot:hover{{transform:translateY(-3px);box-shadow:0 14px 34px var(--glow-bot)}}
.btn-ghost{{background:var(--card);color:var(--text);border-color:var(--border-strong)}}
.btn-ghost:hover{{transform:translateY(-3px);border-color:var(--accent)}}
.stats{{display:flex;gap:16px;flex-wrap:wrap}}
.stat{{position:relative;display:flex;align-items:center;gap:14px;text-align:left;padding:16px 20px;background:var(--card);border:1px solid var(--border);border-radius:16px;cursor:pointer;font-family:var(--font-body);color:var(--text);overflow:hidden;transition:transform .3s var(--ease),border-color .3s,box-shadow .3s}}
.stat::before{{content:'';position:absolute;inset:0;background:var(--grad);opacity:0;transition:opacity .3s}}
.stat:hover,.stat:focus-visible{{transform:translateY(-4px);border-color:var(--accent);box-shadow:0 12px 30px var(--glow)}}
.stat:hover::before{{opacity:.07}}
.stat:active{{transform:translateY(-1px) scale(.97)}}
.stat .stat-ic{{font-size:1.5rem;filter:drop-shadow(0 4px 10px var(--glow));transition:transform .3s var(--ease)}}
.stat:hover .stat-ic{{transform:scale(1.2) rotate(-8deg)}}
.stat .stat-body{{display:flex;flex-direction:column}}
.stat .num{{position:relative;font-family:var(--font-head);font-size:1.9rem;font-weight:700;line-height:1.15;background:var(--grad);-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent}}
.stat .lbl{{font-size:.78rem;color:var(--text-faint);font-weight:500;letter-spacing:.04em;text-transform:uppercase}}
.stat .stat-go{{margin-left:auto;font-size:1rem;color:var(--accent);opacity:0;transform:translateX(-8px);transition:all .3s var(--ease)}}
.stat:hover .stat-go,.stat:focus-visible .stat-go{{opacity:1;transform:none}}
.stat .ripple{{position:absolute;border-radius:50%;background:var(--glow);transform:scale(0);animation:ripple .65s var(--ease) forwards;pointer-events:none}}
@keyframes ripple{{to{{transform:scale(3.2);opacity:0}}}}

/* portrait */
.portrait{{position:relative;display:flex;justify-content:center}}
.portrait .frame{{position:relative;width:min(360px,80vw);aspect-ratio:1/1;border-radius:50%;overflow:hidden;border:2px solid var(--border-strong);box-shadow:var(--shadow),0 0 60px var(--glow);animation:float 7s ease-in-out infinite}}
.portrait .frame img{{width:100%;height:100%;object-fit:cover;object-position:center;display:block}}
@keyframes float{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-14px)}}}}
.portrait .ring{{position:absolute;top:50%;left:50%;transform:translate(-50%,-50%);width:118%;aspect-ratio:1;border-radius:50%;border:1.5px dashed var(--border-strong);animation:spin 40s linear infinite;pointer-events:none}}
@keyframes spin{{to{{transform:translate(-50%,-50%) rotate(360deg)}}}}
.float-chip{{position:absolute;display:flex;align-items:center;gap:9px;padding:10px 16px;background:var(--card);border:1px solid var(--border-strong);border-radius:14px;box-shadow:var(--shadow);font-size:.82rem;font-weight:600;animation:float 6s ease-in-out infinite;z-index:2}}
.float-chip img{{width:20px;height:20px}}
.float-chip.c1{{top:4%;left:-8%;animation-delay:-1.5s}}
.float-chip.c2{{bottom:14%;right:-10%;animation-delay:-3s}}
.float-chip.c3{{bottom:-4%;left:2%;animation-delay:-4.5s}}

/* ============ SECTIONS ============ */
section{{padding:96px 0;position:relative}}
.sec-head{{margin-bottom:56px;max-width:680px}}
.kicker{{display:inline-flex;align-items:center;gap:8px;font-size:.78rem;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--accent);margin-bottom:14px}}
.kicker::before{{content:'';width:26px;height:2px;background:var(--grad);border-radius:2px}}
.sec-head h2{{font-family:var(--font-head);font-size:clamp(1.9rem,3.6vw,2.7rem);font-weight:700;letter-spacing:-.02em;line-height:1.15}}
.sec-head p{{color:var(--text-soft);margin-top:14px;font-size:1rem}}

/* reveal */
.reveal{{opacity:0;transform:translateY(34px);transition:opacity .8s var(--ease),transform .8s var(--ease)}}
.reveal.in{{opacity:1;transform:none}}
.reveal.d1{{transition-delay:.1s}}.reveal.d2{{transition-delay:.2s}}.reveal.d3{{transition-delay:.3s}}

/* ============ FEATURED AI BOT HERO CARD ============ */
.bot-showcase{{
  background:linear-gradient(135deg, rgba(168,85,247,.12), rgba(34,211,238,.08));
  border:1px solid rgba(168,85,247,.35);
  border-radius:24px;
  padding:42px;
  margin-bottom:48px;
  position:relative;
  overflow:hidden;
  box-shadow:0 20px 50px rgba(168,85,247,.15);
}}
.bot-showcase::after{{
  content:'';
  position:absolute;
  top:-80px;
  right:-80px;
  width:240px;
  height:240px;
  border-radius:50%;
  background:var(--grad-bot);
  filter:blur(80px);
  opacity:.3;
  pointer-events:none;
}}
.bot-header{{display:flex;align-items:center;justify-content:space-between;gap:20px;flex-wrap:wrap;margin-bottom:24px}}
.bot-badge{{display:inline-flex;align-items:center;gap:8px;padding:6px 14px;border-radius:999px;background:rgba(168,85,247,.2);border:1px solid rgba(168,85,247,.4);color:#d8b4fe;font-size:.8rem;font-weight:700;letter-spacing:.05em;text-transform:uppercase}}
.bot-title{{font-family:var(--font-head);font-size:clamp(1.6rem,3vw,2.2rem);font-weight:800;color:var(--text);margin-top:8px}}
.bot-usefulness{{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:20px;margin:24px 0 36px}}
.use-item{{background:var(--card);border:1px solid var(--border);border-radius:16px;padding:20px;transition:all .3s var(--ease)}}
.use-item:hover{{transform:translateY(-4px);border-color:rgba(168,85,247,.5);box-shadow:0 10px 25px var(--glow-bot)}}
.use-item .icon{{font-size:1.6rem;margin-bottom:10px;display:inline-block}}
.use-item h4{{font-family:var(--font-head);font-size:1.02rem;font-weight:600;margin-bottom:6px}}
.use-item p{{font-size:.88rem;color:var(--text-soft)}}
.bot-links{{display:flex;gap:14px;flex-wrap:wrap;margin-top:28px}}

/* ============ STORY / TIMELINE ============ */
.story{{display:grid;grid-template-columns:1fr;gap:0;position:relative;max-width:760px}}
.story::before{{content:'';position:absolute;left:23px;top:10px;bottom:10px;width:2px;background:linear-gradient(to bottom,var(--accent),var(--accent-2),transparent)}}
.chapter{{position:relative;padding:0 0 48px 76px}}
.chapter:last-child{{padding-bottom:0}}
.chapter .node{{position:absolute;left:8px;top:2px;width:32px;height:32px;border-radius:50%;background:var(--card);border:2px solid var(--accent);display:grid;place-items:center;font-size:.85rem;z-index:1;box-shadow:0 0 0 6px var(--bg),0 0 18px var(--glow)}}
.chapter .when{{font-size:.78rem;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:var(--accent-2);margin-bottom:6px}}
.chapter h3{{font-family:var(--font-head);font-size:1.25rem;font-weight:600;margin-bottom:8px}}
.chapter p{{color:var(--text-soft);font-size:.96rem;max-width:600px}}
.chapter .score{{display:inline-block;margin-top:10px;padding:4px 12px;border-radius:999px;background:var(--chip);border:1px solid var(--border);font-size:.78rem;font-weight:600;color:var(--text-soft)}}

/* ============ SKILLS ============ */
.skill-grid{{display:grid;grid-template-columns:repeat(2,1fr);gap:22px}}
.skill-card{{background:var(--card);border:1px solid var(--border);border-radius:var(--radius);padding:30px;transition:all .35s var(--ease);position:relative;overflow:hidden}}
.skill-card::before{{content:'';position:absolute;top:0;left:0;right:0;height:3px;background:var(--grad);opacity:0;transition:opacity .35s}}
.skill-card:hover{{transform:translateY(-6px);border-color:var(--border-strong);box-shadow:var(--shadow)}}
.skill-card:hover::before{{opacity:1}}
.skill-card h3{{font-family:var(--font-head);font-size:1.05rem;font-weight:600;margin-bottom:6px;display:flex;align-items:center;gap:10px}}
.skill-card h3 .emoji{{font-size:1.2rem}}
.skill-card .sub{{font-size:.85rem;color:var(--text-faint);margin-bottom:20px}}
.tools{{display:flex;flex-wrap:wrap;gap:10px}}
.tool{{display:inline-flex;align-items:center;gap:8px;padding:9px 14px;border-radius:12px;background:var(--chip);border:1px solid var(--border);font-size:.86rem;font-weight:500;transition:all .25s var(--ease);cursor:default}}
.tool:hover{{transform:translateY(-3px) scale(1.03);border-color:var(--accent);box-shadow:0 6px 18px var(--glow)}}
.tool img{{width:19px;height:19px;object-fit:contain}}
.tool .fb{{width:19px;height:19px;display:none;place-items:center;font-size:.75rem;border-radius:5px;background:var(--icon-well)}}

/* ============ EXPERIENCE ============ */
.xp-list{{display:flex;flex-direction:column;gap:26px}}
.xp-card{{background:var(--card);border:1px solid var(--border);border-radius:var(--radius);padding:34px 36px;transition:all .35s var(--ease);position:relative;overflow:hidden}}
.xp-card:hover{{transform:translateY(-5px);box-shadow:var(--shadow);border-color:var(--border-strong)}}
.xp-card::after{{content:'';position:absolute;top:-60px;right:-60px;width:180px;height:180px;border-radius:50%;background:var(--glow);filter:blur(60px);opacity:0;transition:opacity .4s}}
.xp-card:hover::after{{opacity:.7}}
.xp-top{{display:flex;justify-content:space-between;align-items:flex-start;gap:16px;flex-wrap:wrap;margin-bottom:16px}}
.xp-top h3{{font-family:var(--font-head);font-size:1.3rem;font-weight:600}}
.xp-top .org{{color:var(--accent-2);font-weight:600;font-size:.95rem}}
.pill{{padding:5px 14px;border-radius:999px;font-size:.76rem;font-weight:700;letter-spacing:.04em}}
.pill.current{{background:rgba(52,211,153,.14);color:var(--success);border:1px solid rgba(52,211,153,.35)}}
.pill.past{{background:var(--chip);color:var(--text-faint);border:1px solid var(--border)}}
.xp-meta{{display:flex;gap:18px;flex-wrap:wrap;font-size:.84rem;color:var(--text-faint);margin-bottom:18px}}
.xp-card ul{{list-style:none;display:flex;flex-direction:column;gap:10px}}
.xp-card li{{position:relative;padding-left:26px;color:var(--text-soft);font-size:.95rem}}
.xp-card li::before{{content:'▹';position:absolute;left:4px;color:var(--accent);font-weight:700}}
.xp-tags{{display:flex;gap:8px;flex-wrap:wrap;margin-top:20px}}
.tag{{padding:5px 12px;border-radius:8px;background:var(--chip);border:1px solid var(--border);font-size:.76rem;font-weight:600;color:var(--text-soft)}}

/* ============ PROJECTS ============ */
.proj-grid{{display:grid;grid-template-columns:1fr 1fr;gap:26px}}
.proj-card{{background:var(--card);border:1px solid var(--border);border-radius:var(--radius);padding:34px;transition:all .35s var(--ease);position:relative;overflow:hidden;display:flex;flex-direction:column}}
.proj-card:hover{{transform:translateY(-7px);box-shadow:var(--shadow);border-color:var(--border-strong)}}
.proj-icon{{width:56px;height:56px;border-radius:16px;display:grid;place-items:center;font-size:1.6rem;margin-bottom:22px;background:var(--grad);box-shadow:0 8px 24px var(--glow)}}
.proj-card h3{{font-family:var(--font-head);font-size:1.28rem;font-weight:600;margin-bottom:12px}}
.proj-card p{{color:var(--text-soft);font-size:.94rem;margin-bottom:20px;flex:1}}
.metric{{background:var(--card-2);border:1px solid var(--border);border-radius:14px;padding:16px 20px;margin-bottom:20px}}
.metric .m-top{{display:flex;justify-content:space-between;font-size:.82rem;font-weight:600;color:var(--text-soft);margin-bottom:9px}}
.metric .m-top b{{color:var(--text);font-family:var(--font-head)}}
.mbar{{height:8px;border-radius:99px;background:var(--chip);overflow:hidden}}
.mbar i{{display:block;height:100%;width:0;border-radius:99px;background:var(--grad);transition:width 1.4s var(--ease) .3s}}
.proj-card.in .mbar i{{width:var(--w)}}

/* ============ CERTS + EDU ============ */
.duo{{display:grid;grid-template-columns:1fr 1fr;gap:26px}}
.plain-card{{background:var(--card);border:1px solid var(--border);border-radius:var(--radius);padding:34px}}
.plain-card h3{{font-family:var(--font-head);font-size:1.15rem;font-weight:600;margin-bottom:22px;display:flex;align-items:center;gap:10px}}
.mini{{display:flex;gap:16px;align-items:flex-start;padding:16px 0;border-bottom:1px solid var(--border)}}
.mini:last-child{{border-bottom:0;padding-bottom:0}}
.mini .ic{{width:42px;height:42px;flex-shrink:0;border-radius:12px;background:var(--chip);border:1px solid var(--border);display:grid;place-items:center;font-size:1.1rem}}
.mini b{{display:block;font-size:.95rem;font-weight:600}}
.mini span{{font-size:.82rem;color:var(--text-faint)}}

/* ============ CONTACT ============ */
.contact-card{{background:var(--card);border:1px solid var(--border-strong);border-radius:28px;padding:70px 40px;text-align:center;position:relative;overflow:hidden}}
.contact-card::before{{content:'';position:absolute;top:-120px;left:50%;transform:translateX(-50%);width:420px;height:280px;background:var(--glow);filter:blur(90px);pointer-events:none}}
.contact-card h2{{font-family:var(--font-head);font-size:clamp(1.9rem,4vw,2.8rem);font-weight:700;letter-spacing:-.02em;margin-bottom:16px;position:relative}}
.contact-card h2 .grad{{background:var(--grad);-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent}}
.contact-card p{{color:var(--text-soft);max-width:520px;margin:0 auto 38px;position:relative}}
.contact-row{{display:flex;gap:16px;justify-content:center;flex-wrap:wrap;position:relative}}
footer{{padding:36px 0;border-top:1px solid var(--border);text-align:center;color:var(--text-faint);font-size:.84rem}}
footer b{{color:var(--text-soft)}}

/* back to top */
#toTop{{position:fixed;bottom:26px;right:26px;width:46px;height:46px;border-radius:14px;background:var(--grad);color:#fff;border:0;font-size:1.1rem;cursor:pointer;opacity:0;pointer-events:none;transition:all .35s var(--ease);box-shadow:0 8px 24px var(--glow);z-index:90}}
#toTop.show{{opacity:1;pointer-events:auto}}
#toTop:hover{{transform:translateY(-4px)}}

/* ============ RESPONSIVE ============ */
@media(max-width:920px){{
  .hero-grid{{grid-template-columns:1fr;gap:60px}}
  .portrait{{order:-1}}
  .skill-grid,.proj-grid,.duo{{grid-template-columns:1fr}}
  .nav-links{{position:fixed;top:64px;right:16px;left:16px;flex-direction:column;align-items:stretch;background:var(--card);border:1px solid var(--border-strong);border-radius:18px;padding:14px;box-shadow:var(--shadow);transform:translateY(-16px);opacity:0;pointer-events:none;transition:all .3s var(--ease)}}
  .nav-links.open{{transform:none;opacity:1;pointer-events:auto}}
  .nav-links a{{padding:12px 16px}}
  .burger{{display:block}}
  .float-chip.c1{{left:-2%}}
  .float-chip.c2{{right:-2%}}
  .hero{{padding-top:110px}}
  .stats{{flex-direction:column;gap:14px}}
  .stat{{width:100%;padding:18px 22px}}
  .stat .stat-go{{opacity:1;transform:none}}
  .stats.in .stat{{animation:statIn .6s var(--ease) backwards}}
  .stats.in .stat:nth-child(1){{animation-delay:.15s}}
  .stats.in .stat:nth-child(2){{animation-delay:.3s}}
  .stats.in .stat:nth-child(3){{animation-delay:.45s}}
}}
@keyframes statIn{{from{{opacity:0;transform:translateX(-28px)}}to{{opacity:1;transform:none}}}}
@media (prefers-reduced-motion:reduce){{
  *,*::before,*::after{{animation-duration:.01ms!important;transition-duration:.01ms!important}}
}}
</style>
</head>
<body>

<div class="aurora"><span></span><span></span><span></span></div>
<div class="grid-bg"></div>

<!-- ============ NAV ============ -->
<nav id="nav">
  <div class="bar">
    <a class="logo" href="#top">Tulasi<em>.</em></a>
    <ul class="nav-links" id="navLinks">
      <li><a href="#bot-spotlight">AI Analyst Bot</a></li>
      <li><a href="#story">My Story</a></li>
      <li><a href="#skills">Toolkit</a></li>
      <li><a href="#experience">Experience</a></li>
      <li><a href="#projects">Projects</a></li>
      <li><a href="#contact">Contact</a></li>
    </ul>
    <div class="nav-cta">
      <a class="btn btn-bot" style="padding: 9px 18px; font-size: 0.88rem;" href="https://ai-data-analyst-tawny.vercel.app/" target="_blank" rel="noopener">⚡ Try AI Data Bot Live</a>
      <button class="theme-btn" id="themeBtn" aria-label="Toggle theme">🌙</button>
      <button class="burger" id="burger" aria-label="Menu">☰</button>
    </div>
  </div>
</nav>

<!-- ============ HERO ============ -->
<header class="hero" id="top">
  <div class="wrap hero-grid">
    <div>
      <span class="badge reveal"><span class="dot"></span>Open to Data Analyst & AI Opportunities</span>
      <h1 class="reveal d1">Hi, I'm <span class="grad">Tulasi Dachepalli</span></h1>
      <div class="roles reveal d1"><span id="roleText"></span><span class="caret"></span></div>
      <p class="lede reveal d2">I turn raw, messy data into intelligent, decision-ready insights. From engineering automated <b>AI Data Analyst Copilots</b> to monitoring live financial trading algorithms and predicting customer churn, I bring datasets to life with tools people love using.</p>
      <div class="cta-row reveal d2">
        <a class="btn btn-bot" href="https://ai-data-analyst-tawny.vercel.app/" target="_blank" rel="noopener">⚡ Try AI Data Bot Live 🚀</a>
        <a class="btn btn-primary" href="#projects">View My Projects <span>→</span></a>
        <a class="btn btn-ghost" href="https://tulasi-dachepalli.github.io/Tulasi-profilo-/" target="_blank" rel="noopener">🌐 Live Portfolio</a>
      </div>
      <div class="stats reveal d3">
        <button class="stat" data-goto="#bot-spotlight" aria-label="See AI Data Analyst Bot">
          <span class="stat-ic">🤖</span>
          <span class="stat-body">
            <span class="num"><span class="count" data-to="70">0</span>%</span>
            <span class="lbl">Time Saved via AI Bot</span>
          </span>
          <span class="stat-go">→</span>
        </button>
        <button class="stat" data-goto="#projects" aria-label="See customer churn project">
          <span class="stat-ic">🎯</span>
          <span class="stat-body">
            <span class="num"><span class="count" data-to="84">0</span>%</span>
            <span class="lbl">Churn Model Accuracy</span>
          </span>
          <span class="stat-go">→</span>
        </button>
        <button class="stat" data-goto="#experience" aria-label="See experience">
          <span class="stat-ic">🚀</span>
          <span class="stat-body">
            <span class="num"><span class="count" data-to="2">0</span></span>
            <span class="lbl">Analytics Internships</span>
          </span>
          <span class="stat-go">→</span>
        </button>
      </div>
    </div>
    <div class="portrait reveal d2">
      <div class="ring"></div>
      <div class="frame">
        <img src="data:image/jpeg;base64,{img_b64}" alt="Portrait of Tulasi Dachepalli" />
      </div>
      <div class="float-chip c1"><img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/python/python-original.svg" alt="" onerror="this.remove()">Python &amp; AI</div>
      <div class="float-chip c2"><img src="https://upload.wikimedia.org/wikipedia/commons/c/cf/New_Power_BI_Logo.svg" alt="" onerror="this.remove()">Power BI</div>
      <div class="float-chip c3">🤖 AI Data Analyst Bot</div>
    </div>
  </div>
</header>

<!-- ============ FEATURED AI BOT SPOTLIGHT ============ -->
<section id="bot-spotlight" style="padding-top: 40px;">
  <div class="wrap">
    <div class="bot-showcase reveal">
      <div class="bot-header">
        <div>
          <span class="bot-badge">⚡ Flagship Innovation Spotlight</span>
          <h2 class="bot-title">AI Data Science &amp; Analyst Copilot 🤖</h2>
        </div>
        <div style="display:flex; gap:12px; flex-wrap:wrap;">
          <a class="btn btn-bot" href="https://ai-data-analyst-tawny.vercel.app/" target="_blank" rel="noopener">⚡ Try AI Data Bot Live 🚀</a>
          <a class="btn btn-ghost" href="https://github.com/Tulasi-Dachepalli/ai-data-analyst" target="_blank" rel="noopener">GitHub Code ↗</a>
        </div>
      </div>
      <p style="color: var(--text-soft); font-size: 1.08rem; max-width: 880px; line-height: 1.7;">
        An end-to-end automated Data Science &amp; Analytics Copilot designed to transform raw tabular datasets into interactive charts, SQL queries, and executive data stories in seconds — accessible live at <a href="https://ai-data-analyst-tawny.vercel.app/" target="_blank" style="color:var(--accent-2); font-weight:700; text-decoration:underline;">https://ai-data-analyst-tawny.vercel.app/</a>.
      </p>

      <!-- SECTION 1: HOW IT CAN BE USEFUL FOR ALL -->
      <h3 style="margin-top: 34px; font-family: var(--font-head); font-size: 1.25rem; font-weight: 700; color: var(--accent-2); border-bottom: 1px solid var(--border); padding-bottom: 8px;">
        💡 How It Can Be Useful For ALL (Target Audiences &amp; Key Value):
      </h3>
      
      <div class="bot-usefulness">
        <div class="use-item">
          <span class="icon">👨‍💻</span>
          <h4>For Data Analysts &amp; Engineers</h4>
          <p>Saves <b>70%+ of manual coding time</b> by automating data cleaning, missing-value imputation, missing data checks, IQR outlier calculations, and Pearson correlation matrices.</p>
        </div>
        <div class="use-item">
          <span class="icon">👔</span>
          <h4>For Business Executives &amp; Managers</h4>
          <p>Translates plain-English business questions (e.g. <i>"What are our top revenue channels and outliers?"</i>) into instant executable SQL queries and visual plots without waiting for reporting queues.</p>
        </div>
        <div class="use-item">
          <span class="icon">🏢</span>
          <h4>For Enterprise Teams &amp; Organizations</h4>
          <p>Enforces zero-trust <b>JWT security</b>, rate limiting, live data processing (14,000+ rows × 22 columns), and 100% mathematical data truthfulness with zero metric fabrication.</p>
        </div>
        <div class="use-item">
          <span class="icon">🎓</span>
          <h4>For Students &amp; Researchers</h4>
          <p>Democratizes data science by allowing anyone to upload raw CSV/Excel files and receive instant statistical summaries, trendlines, and interactive distribution graphs.</p>
        </div>
      </div>

      <!-- SECTION 2: WHAT WE DID & BUILT -->
      <h3 style="margin-top: 32px; font-family: var(--font-head); font-size: 1.25rem; font-weight: 700; color: #d8b4fe; border-bottom: 1px solid var(--border); padding-bottom: 8px;">
        🛠️ What We Did &amp; Accomplished (Engineering &amp; Security Audits):
      </h3>
      
      <div class="bot-usefulness">
        <div class="use-item">
          <span class="icon">🔒</span>
          <h4>Zero-Trust Security &amp; Auth Lockdown</h4>
          <p>Enforced JWT authentication on all protected backend APIs, locked down CORS origins, active rate limiting, and disabled browser autofill on Admin Danger Zone controls (<code>autoComplete="off"</code>).</p>
        </div>
        <div class="use-item">
          <span class="icon">🌐</span>
          <h4>Full-Stack Production Deployment</h4>
          <p>Architected and deployed a resilient Vercel frontend (<a href="https://ai-data-analyst-tawny.vercel.app/" target="_blank" style="color:var(--accent-2); text-decoration:underline;">ai-data-analyst-tawny.vercel.app</a>) and Render Node.js backend container with Vercel API proxy rewriting.</p>
        </div>
        <div class="use-item">
          <span class="icon">💬</span>
          <h4>Continuous Threaded Chat UI &amp; Suite</h4>
          <p>Engineered line-by-line streaming conversational threads (<code>👤 User</code> / <code>🤖 AI Analyst</code>) with smooth auto-scroll, 1-click ⛶ Fullscreen mode, live credit meters, and dark pricing modals.</p>
        </div>
        <div class="use-item">
          <span class="icon">🏆</span>
          <h4>100% Zero-Error Release Verification</h4>
          <p>Resolved backend build syntax errors and global credit fallbacks (<code>consumeCredit</code>), passing comprehensive live audit tests with 0 red console errors.</p>
        </div>
      </div>

      <div class="bot-links">
        <a class="btn btn-bot" style="font-size:1rem; padding: 14px 28px;" href="https://ai-data-analyst-tawny.vercel.app/" target="_blank" rel="noopener">⚡ Try AI Data Bot Live Now 🚀</a>
        <a class="btn btn-primary" href="https://tulasi-dachepalli.github.io/Tulasi-profilo-/" target="_blank" rel="noopener">🌐 Live Portfolio Link</a>
        <a class="btn btn-ghost" href="https://github.com/Tulasi-Dachepalli/ai-data-analyst" target="_blank" rel="noopener">💻 GitHub Source Code</a>
      </div>
    </div>
  </div>
</section>

<!-- ============ STORY ============ -->
<section id="story">
  <div class="wrap">
    <div class="sec-head reveal">
      <span class="kicker">My Story</span>
      <h2>From curiosity about numbers<br>to building AI data copilots.</h2>
      <p>Every analyst has an origin story. Mine runs through Hyderabad — a steady climb from mathematics &amp; statistics to high-frequency financial data and AI automation.</p>
    </div>
    <div class="story">
      <div class="chapter reveal">
        <div class="node">🌱</div>
        <div class="when">2017 · Where it began</div>
        <h3>A head for numbers — TS Model School</h3>
        <p>I finished high school with a 95% score, driven by a natural affinity for mathematics and logical problem-solving.</p>
        <span class="score">SSC · 95%</span>
      </div>
      <div class="chapter reveal">
        <div class="node">📐</div>
        <div class="when">2017 – 2019 · Building the base</div>
        <h3>Maths, Physics &amp; Chemistry — TS Model College</h3>
        <p>Intermediate studies in MPC sharpened my quantitative mindset — learning to break multi-variable problems into structured components.</p>
        <span class="score">Intermediate · 62%</span>
      </div>
      <div class="chapter reveal">
        <div class="node">🎓</div>
        <div class="when">2019 – 2022 · Formal grounding</div>
        <h3>B.Sc. in Mathematics, Statistics &amp; Computer Science</h3>
        <p>At Annie Besant Women's Degree College, statistics provided the mathematical rigor while computer science provided the analytical tools to transform raw numbers into strategic knowledge.</p>
        <span class="score">B.Sc. MSCS · 79%</span>
      </div>
      <div class="chapter reveal">
        <div class="node">📊</div>
        <div class="when">Feb – Mar 2025 · Hands-on visualization</div>
        <h3>Data Visualization Intern — Excelatar</h3>
        <p>Cleaned and validated 6 complex datasets using SQL, created interactive Looker Studio & Power BI dashboards, and assisted in building robust ETL workflows.</p>
      </div>
      <div class="chapter reveal">
        <div class="node">🚀</div>
        <div class="when">Aug – Dec 2025 · FinTech & Trading Analytics</div>
        <h3>Data Analyst Intern — Toriox</h3>
        <p>Analyzed real-time trading metrics and automated bot execution strategies. Engineered financial datasets using SQL & Python to detect performance bottlenecks in live markets.</p>
      </div>
      <div class="chapter reveal">
        <div class="node">🤖</div>
        <div class="when">Current · AI Automation & Innovation</div>
        <h3>Building the AI Data Analyst Bot & Ready for Roles</h3>
        <p>Developed &amp; audited an intelligent AI Data Analyst Bot to automate data exploration while seeking full-time Data Analyst roles where data-driven insights create measurable business value.</p>
      </div>
    </div>
  </div>
</section>

<!-- ============ SKILLS ============ -->
<section id="skills" style="background:var(--bg-soft)">
  <div class="wrap">
    <div class="sec-head reveal">
      <span class="kicker">Toolkit</span>
      <h2>The tools &amp; technologies I use.</h2>
      <p>A comprehensive technical stack covering the full data lifecycle — from raw ETL to AI-powered insights.</p>
    </div>
    <div class="skill-grid">
      <div class="skill-card reveal">
        <h3><span class="emoji">💻</span>Programming &amp; Database Querying</h3>
        <div class="sub">Data manipulation, query optimization &amp; logic building</div>
        <div class="tools">
          <span class="tool"><img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/python/python-original.svg" alt="Python" onerror="this.style.display='none';this.nextElementSibling.style.display='grid'"><span class="fb">🐍</span>Python</span>
          <span class="tool"><img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/azuresqldatabase/azuresqldatabase-original.svg" alt="SQL" onerror="this.style.display='none';this.nextElementSibling.style.display='grid'"><span class="fb">🗄️</span>SQL &amp; PostgreSQL</span>
          <span class="tool"><img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/c/c-original.svg" alt="C" onerror="this.style.display='none';this.nextElementSibling.style.display='grid'"><span class="fb">C</span>C Programming</span>
          <span class="tool"><img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/git/git-original.svg" alt="Git" onerror="this.style.display='none';this.nextElementSibling.style.display='grid'"><span class="fb">⎇</span>Git &amp; GitHub</span>
        </div>
      </div>
      <div class="skill-card reveal d1">
        <h3><span class="emoji">🧠</span>Data Science &amp; AI Copilots</h3>
        <div class="sub">Automated analytics, EDA &amp; predictive modeling</div>
        <div class="tools">
          <span class="tool">🤖 AI Data Analyst Bot</span>
          <span class="tool"><img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/pandas/pandas-original.svg" alt="Pandas" onerror="this.style.display='none';this.nextElementSibling.style.display='grid'"><span class="fb">🐼</span>Pandas</span>
          <span class="tool"><img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/numpy/numpy-original.svg" alt="NumPy" onerror="this.style.display='none';this.nextElementSibling.style.display='grid'"><span class="fb">∑</span>NumPy</span>
          <span class="tool"><img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/scikitlearn/scikitlearn-original.svg" alt="scikit-learn" onerror="this.style.display='none';this.nextElementSibling.style.display='grid'"><span class="fb">🤖</span>Scikit-learn</span>
          <span class="tool">📉 Regression Analysis</span>
          <span class="tool">🏷️ Classification</span>
        </div>
      </div>
      <div class="skill-card reveal d1">
        <h3><span class="emoji">📊</span>Business Intelligence &amp; Dashboards</h3>
        <div class="sub">Turning complex datasets into executive visuals</div>
        <div class="tools">
          <span class="tool"><img src="https://upload.wikimedia.org/wikipedia/commons/c/cf/New_Power_BI_Logo.svg" alt="Power BI" onerror="this.style.display='none';this.nextElementSibling.style.display='grid'"><span class="fb">📊</span>Power BI</span>
          <span class="tool"><img src="https://ssl.gstatic.com/analytics-lego/svg/ic_looker_studio.svg" alt="Looker Studio" onerror="this.style.display='none';this.nextElementSibling.style.display='grid'"><span class="fb">📈</span>Looker Studio</span>
          <span class="tool">🧮 DAX Measures</span>
          <span class="tool">🎯 KPI Reporting</span>
          <span class="tool">🖥️ Interactive Storytelling</span>
        </div>
      </div>
      <div class="skill-card reveal d2">
        <h3><span class="emoji">🛠️</span>Productivity &amp; Data Pipelines</h3>
        <div class="sub">Data cleaning, workflow optimization &amp; ETL</div>
        <div class="tools">
          <span class="tool"><img src="https://upload.wikimedia.org/wikipedia/commons/7/73/Microsoft_Excel_2013-2019_logo.svg" alt="Excel" onerror="this.style.display='none';this.nextElementSibling.style.display='grid'"><span class="fb">📗</span>Excel · Pivot Tables</span>
          <span class="tool"><img src="https://commons.wikimedia.org/wiki/Special:FilePath/Microsoft%20PowerPoint%202013-2019%20logo.svg" alt="PowerPoint" onerror="this.style.display='none';this.nextElementSibling.style.display='grid'"><span class="fb">📙</span>PowerPoint</span>
          <span class="tool"><img src="https://commons.wikimedia.org/wiki/Special:FilePath/Microsoft%20Word%202013-2019%20logo.svg" alt="Word" onerror="this.style.display='none';this.nextElementSibling.style.display='grid'"><span class="fb">📘</span>MS Word</span>
          <span class="tool">🔄 ETL Data Workflows</span>
        </div>
      </div>
    </div>
  </div>
</section>

<!-- ============ EXPERIENCE ============ -->
<section id="experience">
  <div class="wrap">
    <div class="sec-head reveal">
      <span class="kicker">Experience</span>
      <h2>Professional Experience</h2>
    </div>
    <div class="xp-list">
      <div class="xp-card reveal">
        <div class="xp-top">
          <div>
            <h3>Data Analyst Intern</h3>
            <div class="org">Toriox</div>
          </div>
          <span class="pill current">Most Recent</span>
        </div>
        <div class="xp-meta"><span>📅 Aug 2025 – Dec 2025</span><span>📍 Hyderabad, India</span></div>
        <ul>
          <li>Conducted performance and efficiency analysis of automated algorithmic trading bots.</li>
          <li>Monitored real-time execution metrics to identify trade anomalies and optimize bot accuracy.</li>
          <li>Structured and processed financial time-series datasets using SQL and Python.</li>
          <li>Collaborated with technical leads to build data reports that reduced execution latency.</li>
        </ul>
        <div class="xp-tags"><span class="tag">Python</span><span class="tag">SQL</span><span class="tag">FinTech</span><span class="tag">Real-Time Analytics</span></div>
      </div>
      <div class="xp-card reveal d1">
        <div class="xp-top">
          <div>
            <h3>Data Visualization Intern</h3>
            <div class="org">Excelatar</div>
          </div>
          <span class="pill past">Internship</span>
        </div>
        <div class="xp-meta"><span>📅 Feb 2025 – Mar 2025</span><span>📍 Hyderabad, India</span></div>
        <ul>
          <li>Analyzed 6 datasets across learner law, opportunity metrics, and Cognito operational domains.</li>
          <li>Cleaned, transformed, and validated raw data for reporting using SQL and Power BI.</li>
          <li>Designed interactive Looker Studio dashboards tracking critical KPIs and trends.</li>
          <li>Assisted in designing ETL pipelines to ensure cross-source data integrity.</li>
        </ul>
        <div class="xp-tags"><span class="tag">SQL</span><span class="tag">Power BI</span><span class="tag">Looker Studio</span><span class="tag">ETL</span></div>
      </div>
    </div>
  </div>
</section>

<!-- ============ PROJECTS ============ -->
<section id="projects" style="background:var(--bg-soft)">
  <div class="wrap">
    <div class="sec-head reveal">
      <span class="kicker">Projects</span>
      <h2>Analytics & AI Portfolio</h2>
      <p>Data solutions engineered to solve real business challenges.</p>
    </div>
    <div class="proj-grid">
      <div class="proj-card reveal" style="grid-column: 1 / -1; border-color: rgba(168,85,247,.4);">
        <div style="display:flex; align-items:center; gap:16px;">
          <div class="proj-icon" style="background:var(--grad-bot)">🤖</div>
          <div>
            <span style="color:var(--accent-2); font-size:.8rem; font-weight:700; text-transform:uppercase; letter-spacing:.06em;">Featured Innovation</span>
            <h3 style="margin-bottom:0;">AI Data Analyst Bot & Copilot</h3>
          </div>
        </div>
        <p style="margin-top:16px;">An automated AI assistant that turns complex tabular datasets into clear visual dashboards, SQL code, and statistical summaries within seconds — saving 70%+ of manual analytical time.</p>
        <div class="metric">
          <div class="m-top"><span>Manual Analysis Time Reduction</span><b>70%+ Time Saved</b></div>
          <div class="mbar"><i style="--w:75%; background: var(--grad-bot);"></i></div>
        </div>
        <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:12px;">
          <div class="xp-tags"><span class="tag">Python</span><span class="tag">AI Analytics</span><span class="tag">SQL Generator</span><span class="tag">Automated EDA</span><span class="tag">JWT Auth</span></div>
          <a class="btn btn-bot" style="padding: 8px 18px; font-size: 0.85rem;" href="https://ai-data-analyst-tawny.vercel.app/" target="_blank" rel="noopener">⚡ Try Live AI Bot ↗</a>
        </div>
      </div>

      <div class="proj-card reveal">
        <div class="proj-icon">🔄</div>
        <h3>Customer Churn Analysis</h3>
        <p>Built a logistic regression classification model to predict customer attrition based on behavioral and demographic factors, paired with a Power BI retention dashboard.</p>
        <div class="metric">
          <div class="m-top"><span>Model Classification Accuracy</span><b>84% Accuracy</b></div>
          <div class="mbar"><i style="--w:84%"></i></div>
        </div>
        <div class="xp-tags"><span class="tag">Python</span><span class="tag">Logistic Regression</span><span class="tag">EDA</span><span class="tag">Power BI</span></div>
      </div>

      <div class="proj-card reveal d1">
        <div class="proj-icon">🚚</div>
        <h3>Supply Chain Efficiency Tracker</h3>
        <p>Analyzed shipment latency, inventory turnover, and delivery performance across geographic regions to eliminate supply chain bottlenecks.</p>
        <div class="metric">
          <div class="m-top"><span>Delivery Bottleneck Optimization</span><b>Verified Cost Impact</b></div>
          <div class="mbar"><i style="--w:88%"></i></div>
        </div>
        <div class="xp-tags"><span class="tag">Trend Analysis</span><span class="tag">Supplier KPIs</span><span class="tag">Cost Optimization</span></div>
      </div>
    </div>
  </div>
</section>

<!-- ============ EDUCATION + CERTS ============ -->
<section id="education">
  <div class="wrap">
    <div class="duo">
      <div class="plain-card reveal">
        <h3>🎓 Education</h3>
        <div class="mini">
          <div class="ic">🏛️</div>
          <div><b>B.Sc. in MSCS — Annie Besant Women's Degree College</b><span>Maths, Statistics &amp; Computer Science · GPA 79% · 2022</span></div>
        </div>
        <div class="mini">
          <div class="ic">📐</div>
          <div><b>Intermediate (MPC) — TS Model College</b><span>Maths, Physics, Chemistry · 62% · 2019</span></div>
        </div>
        <div class="mini">
          <div class="ic">🏫</div>
          <div><b>High School (SSC) — TS Model School</b><span>95% · 2017</span></div>
        </div>
      </div>
      <div class="plain-card reveal d1">
        <h3>📜 Certification &amp; Professional Growth</h3>
        <div class="mini">
          <div class="ic">🤖</div>
          <div><b>AI Tools Workshop Certificate</b><span>Unikaksha</span></div>
        </div>
        <div class="mini">
          <div class="ic">📈</div>
          <div><b>Continuous Upskilling</b><span>Machine learning, DAX data modeling, and automated AI analytics copilots</span></div>
        </div>
      </div>
    </div>
  </div>
</section>

<!-- ============ CONTACT ============ -->
<section id="contact">
  <div class="wrap">
    <div class="contact-card reveal">
      <h2>Ready to bring data intelligence to <span class="grad">your team?</span></h2>
      <p>I am actively seeking Data Analyst & AI Analytics opportunities. Whether you have a project or a role to discuss, my inbox is always open.</p>
      <div class="contact-row">
        <a class="btn btn-primary" href="mailto:tulasidachepally9393@gmail.com">✉️ tulasidachepally9393@gmail.com</a>
        <a class="btn btn-ghost" href="tel:+919390364929">📞 +91 93903 64929</a>
      </div>
      <div class="contact-row" style="margin-top:16px">
        <a class="btn btn-bot" href="https://ai-data-analyst-tawny.vercel.app/" target="_blank" rel="noopener">⚡ Try AI Data Bot Live 🚀</a>
        <a class="btn btn-ghost" href="https://tulasi-dachepalli.github.io/Tulasi-profilo-/" target="_blank" rel="noopener">🌐 Live Portfolio Link</a>
        <a class="btn btn-ghost" href="https://www.linkedin.com/in/tulasi-dachepalli-14497122a" target="_blank" rel="noopener">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="#0A66C2" aria-hidden="true"><path d="M20.45 20.45h-3.55v-5.57c0-1.33-.03-3.04-1.85-3.04-1.86 0-2.14 1.45-2.14 2.94v5.67H9.35V9h3.41v1.56h.05c.48-.9 1.64-1.85 3.37-1.85 3.6 0 4.27 2.37 4.27 5.46v6.28zM5.34 7.43a2.06 2.06 0 1 1 0-4.12 2.06 2.06 0 0 1 0 4.12zM7.12 20.45H3.56V9h3.56v11.45zM22.22 0H1.77C.79 0 0 .77 0 1.72v20.55C0 23.23.79 24 1.77 24h20.45c.98 0 1.78-.77 1.78-1.73V1.72C24 .77 23.2 0 22.22 0z"/></svg>
          LinkedIn</a>
        <a class="btn btn-ghost" href="https://github.com/Tulasi-Dachepalli" target="_blank" rel="noopener">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 .3a12 12 0 0 0-3.79 23.39c.6.11.82-.26.82-.58v-2.03c-3.34.73-4.04-1.61-4.04-1.61-.55-1.39-1.33-1.76-1.33-1.76-1.09-.75.08-.73.08-.73 1.2.08 1.84 1.24 1.84 1.24 1.07 1.83 2.81 1.3 3.5 1 .1-.78.42-1.31.76-1.61-2.66-.3-5.47-1.33-5.47-5.93 0-1.31.47-2.38 1.24-3.22-.13-.3-.54-1.52.11-3.18 0 0 1.01-.32 3.3 1.23a11.5 11.5 0 0 1 6.01 0c2.29-1.55 3.3-1.23 3.3-1.23.65 1.66.24 2.88.12 3.18.77.84 1.23 1.91 1.23 3.22 0 4.61-2.81 5.63-5.49 5.92.43.38.82 1.11.82 2.24v3.32c0 .32.21.7.82.58A12 12 0 0 0 12 .3z"/></svg>
          GitHub</a>
      </div>
    </div>
  </div>
</section>

<footer>
  <div class="wrap">© <span id="year"></span> <b>Tulasi Dachepalli</b> · Data Analyst &amp; AI Copilot Developer · Hyderabad, India</div>
</footer>

<button id="toTop" aria-label="Back to top">↑</button>

<script>
/* ---------- theme toggle ---------- */
const root=document.documentElement,themeBtn=document.getElementById('themeBtn');
const saved=localStorage.getItem('theme');
if(saved){{root.dataset.theme=saved}}
const syncIcon=()=>themeBtn.textContent=root.dataset.theme==='dark'?'☀️':'🌙';
syncIcon();
themeBtn.addEventListener('click',()=>{{
  root.dataset.theme=root.dataset.theme==='dark'?'light':'dark';
  localStorage.setItem('theme',root.dataset.theme);
  syncIcon();
}});

/* ---------- nav ---------- */
const nav=document.getElementById('nav'),links=document.getElementById('navLinks'),burger=document.getElementById('burger'),toTop=document.getElementById('toTop');
addEventListener('scroll',()=>{{
  nav.classList.toggle('scrolled',scrollY>30);
  toTop.classList.toggle('show',scrollY>600);
}},{{passive:true}});
burger.addEventListener('click',()=>links.classList.toggle('open'));
links.querySelectorAll('a').forEach(a=>a.addEventListener('click',()=>links.classList.remove('open')));
toTop.addEventListener('click',()=>scrollTo({{top:0,behavior:'smooth'}}));

/* ---------- typing roles ---------- */
const roles=['Data Analyst','AI Data Bot Developer','Dashboard Storyteller','SQL & Python Specialist'];
const roleEl=document.getElementById('roleText');
let ri=0,ci=0,deleting=false;
(function type(){{
  const word=roles[ri];
  roleEl.textContent=word.slice(0,ci);
  if(!deleting&&ci<word.length){{ci++;setTimeout(type,70)}}
  else if(!deleting){{deleting=true;setTimeout(type,1800)}}
  else if(ci>0){{ci--;setTimeout(type,38)}}
  else{{deleting=false;ri=(ri+1)%roles.length;setTimeout(type,350)}}
}})();

/* ---------- scroll reveal ---------- */
const io=new IntersectionObserver(entries=>{{
  entries.forEach(e=>{{
    if(e.isIntersecting){{
      e.target.classList.add('in');
      if(e.target.querySelector('.count'))animateCounts(e.target);
      io.unobserve(e.target);
    }}
  }});
}},{{threshold:.15}});
document.querySelectorAll('.reveal,.proj-card').forEach(el=>io.observe(el));

/* ---------- counters ---------- */
function animateCounts(scope){{
  scope.querySelectorAll('.count').forEach(el=>{{
    const to=+el.dataset.to,dur=1400,t0=performance.now();
    (function tick(t){{
      const p=Math.min((t-t0)/dur,1);
      el.textContent=Math.round(to*(1-Math.pow(1-p,3)));
      if(p<1)requestAnimationFrame(tick);
    }})(t0);
  }});
}}

/* ---------- subtle tilt on project cards ---------- */
document.querySelectorAll('.proj-card,.skill-card,.bot-showcase').forEach(card=>{{
  card.addEventListener('mousemove',e=>{{
    const r=card.getBoundingClientRect();
    const x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;
    card.style.transform=`translateY(-6px) rotateX(${{-y*4}}deg) rotateY(${{x*4}}deg)`;
  }});
  card.addEventListener('mouseleave',()=>card.style.transform='');
}});

/* ---------- interactive hero stats: ripple + jump to section ---------- */
document.querySelectorAll('.stat').forEach(stat=>{{
  stat.addEventListener('click',e=>{{
    const r=stat.getBoundingClientRect(),d=Math.max(r.width,r.height);
    const rip=document.createElement('span');
    rip.className='ripple';
    rip.style.cssText=`width:${{d}}px;height:${{d}}px;left:${{e.clientX-r.left-d/2}}px;top:${{e.clientY-r.top-d/2}}px`;
    stat.appendChild(rip);
    rip.addEventListener('animationend',()=>rip.remove());
    const target=document.querySelector(stat.dataset.goto);
    setTimeout(()=>target&&target.scrollIntoView({{behavior:'smooth'}}),180);
  }});
}});

document.getElementById('year').textContent=new Date().getFullYear();
</script>
</body>
</html>
"""

with open(r"c:/Users/91939/New folder/index.html", "w", encoding="utf-8") as f:
    f.write(html_content)

with open(r"c:/Users/91939/New folder/portfolio.html", "w", encoding="utf-8") as f:
    f.write(html_content)

print("SUCCESSFULLY GENERATED INDEX.HTML AND PORTFOLIO.HTML WITH TRY AI DATA BOT LIVE LINK AND USEFULNESS FOR ALL")
