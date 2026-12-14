#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""يبني موقع مصحف النور: صفحات ثابتة للقرآن الكريم + بث إذاعة القرآن الكريم."""
import json, os, shutil, urllib.request

BASE = "https://quran-noor-bsl.pages.dev/"
SITE = "مصحف النور"
OUT = "_site"
CSS = r""":root{--bg:#faf7ef;--panel:#fffdf7;--ink:#1d2a23;--muted:#5f6b64;--green:#0f5132;--green2:#14684a;--soft:#e8f0e9;--gold:#b08d57;--line:#e5dcc8;--r:14px;--sh:0 1px 2px rgba(20,40,30,.06),0 10px 26px rgba(20,40,30,.05)}
@media(prefers-color-scheme:dark){:root{--bg:#111714;--panel:#17201b;--ink:#e9eee9;--muted:#a4b1a9;--green:#4ea87b;--green2:#5cbb8b;--soft:#1b2b23;--gold:#d3b184;--line:#28332c}}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font-family:"Segoe UI","Noto Naskh Arabic",Tahoma,system-ui,sans-serif;line-height:1.75;font-size:17px}
a{color:var(--green);text-decoration:none}a:hover{text-decoration:underline}
h1,h2,h3{line-height:1.4;margin:0 0 .5em}
h1{font-size:clamp(1.5rem,5vw,2.1rem);font-weight:800}
h2{font-size:clamp(1.2rem,3.6vw,1.5rem)}
p{margin:0 0 1em}
.sr-only{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
.wrap{max-width:980px;margin:0 auto;padding:0 16px}.center{text-align:center}
.hdr{position:sticky;top:0;z-index:20;background:var(--bg);border-bottom:1px solid var(--line)}
.hdr-in{display:flex;align-items:center;justify-content:space-between;gap:12px;min-height:58px;flex-wrap:wrap}
.brand{display:flex;align-items:center;gap:8px;font-weight:800;color:var(--green);font-size:1.1rem}
.brand-mark{color:var(--gold);font-size:1.35rem}
.nav{display:flex;gap:14px;flex-wrap:wrap;font-size:.95rem}.nav a{color:var(--muted)}.nav a:hover{color:var(--green)}
.hero{background:linear-gradient(160deg,var(--green),#0a3b25);color:#fff;padding:34px 0 26px}
.hero h1{color:#fff}.hero .lead{color:#dcebe1;max-width:44ch}
.live-card{display:flex;align-items:center;gap:14px;justify-content:space-between;flex-wrap:wrap;background:rgba(255,255,255,.1);border:1px solid rgba(255,255,255,.22);border-radius:var(--r);padding:14px 16px;margin-top:16px}
.live-info{display:flex;align-items:center;gap:10px}.live-info strong{display:block}
.live-sub{display:block;color:#cfe3d7;font-size:.82rem}
.live-dot{width:10px;height:10px;border-radius:50%;background:#ff5a5a;flex:0 0 auto}
.btn-live{background:var(--gold);color:#241a09;border:0;border-radius:999px;padding:11px 22px;font:inherit;font-weight:800;cursor:pointer}
.btn-big{padding:14px 30px;font-size:1.05rem}
.live-status{color:#ffe9c9;font-size:.9rem;margin:10px 0 0;min-height:1.2em}
.sec{padding:26px 0}.sec-head{margin-bottom:14px}.sec-sub{color:var(--muted);font-size:.95rem;margin:0}
.lead{color:var(--muted);font-size:1.02rem;max-width:60ch}.sub{color:var(--muted);font-size:.92rem;margin:-.4em 0 1.2em}
.h2-small{font-size:1.1rem;margin:1.6em 0 .6em}.bullets{padding-inline-start:1.2em}.bullets li{margin-bottom:.5em}
.srch{display:block;margin:0 0 16px}.srch-lbl{display:block;font-size:.85rem;color:var(--muted);margin-bottom:4px}
#q{width:100%;padding:12px 14px;border-radius:12px;border:1px solid var(--line);background:var(--panel);color:var(--ink);font:inherit}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(148px,1fr));gap:10px}
.grid-rec{grid-template-columns:repeat(auto-fill,minmax(210px,1fr))}
.card{display:flex;flex-direction:column;gap:2px;padding:12px 14px;background:var(--panel);border:1px solid var(--line);border-radius:var(--r);color:var(--ink)}
.card:hover{border-color:var(--gold);text-decoration:none;box-shadow:var(--sh)}
.card-num{color:var(--gold);font-weight:700;font-size:.85rem}.card-name{font-weight:700;font-size:1.05rem}.card-meta{color:var(--muted);font-size:.78rem}
.no-res{color:var(--muted);margin-top:14px}
.player{background:var(--panel);border:1px solid var(--line);border-radius:var(--r);padding:16px;box-shadow:var(--sh);margin:0 0 20px}
.now{font-size:.95rem;color:var(--muted);margin-bottom:10px;display:flex;align-items:center;gap:8px}.now strong{color:var(--ink)}
audio{width:100%;margin:6px 0 12px}
.rec-picker{display:flex;flex-wrap:wrap;gap:8px}
.rec-btn{background:var(--soft);color:var(--green);border:1px solid transparent;border-radius:999px;padding:8px 14px;font:inherit;font-size:.9rem;cursor:pointer}
.rec-btn.is-active{background:var(--green);color:#fff;font-weight:700}
.player-foot{display:flex;align-items:center;gap:12px;flex-wrap:wrap;margin-top:14px}
.btn-dl{display:inline-block;background:var(--green);color:#fff;padding:10px 18px;border-radius:10px;font-weight:700;font-size:.95rem}
.btn-dl:hover{background:var(--green2);color:#fff;text-decoration:none}
.hint{color:var(--muted);font-size:.82rem}
.live-player audio{display:none}
.mushaf-wrap{background:var(--panel);border:1px solid var(--line);border-radius:var(--r);padding:18px 16px;margin-bottom:22px}
.bismillah{text-align:center;font-family:"Amiri Quran","Traditional Arabic",serif;font-size:clamp(1.25rem,4.4vw,1.6rem);margin:.2em 0 1em;color:var(--green)}
.mushaf{font-family:"Amiri Quran","Traditional Arabic",serif;font-size:clamp(1.3rem,4.6vw,1.65rem);line-height:2.35;text-align:justify;margin:0}
.ayah-num{color:var(--gold);font-size:.8em;padding:0 .15em;white-space:nowrap}
.dl-list{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:8px}
.dl-list a{display:flex;justify-content:space-between;gap:8px;padding:10px 12px;background:var(--panel);border:1px solid var(--line);border-radius:10px;color:var(--ink);font-size:.92rem}
.dl-size{color:var(--muted);font-size:.78rem}
.table-wrap{overflow-x:auto;border:1px solid var(--line);border-radius:var(--r);background:var(--panel);margin:16px 0}
.tbl{width:100%;border-collapse:collapse;font-size:.95rem}
.tbl th,.tbl td{padding:10px 12px;border-bottom:1px solid var(--line);text-align:right}
.tbl thead th{background:var(--soft);color:var(--green)}
.t-num{color:var(--gold);font-weight:700;width:3em}.t-meta{color:var(--muted);font-size:.85rem;white-space:nowrap}.t-dl{color:var(--muted);font-size:.85rem}
.pager{display:flex;align-items:center;justify-content:space-between;gap:10px;margin:26px 0 10px;flex-wrap:wrap}
.pg{padding:10px 14px;border:1px solid var(--line);border-radius:10px;background:var(--panel);font-size:.92rem}
.crumbs{font-size:.85rem;color:var(--muted);padding-top:16px}.crumbs a{color:var(--muted)}
.info-box{background:var(--soft);border:1px solid var(--line);border-radius:var(--r);padding:18px}.info-box h2{color:var(--green);font-size:1.1rem}
.ad-slot{margin:22px 0;min-height:100px;border:1px dashed var(--line);border-radius:var(--r);display:flex;align-items:center;justify-content:center}
.ad-label{color:var(--muted);font-size:.75rem}
.ftr{margin-top:36px;padding:26px 0 34px;border-top:1px solid var(--line);color:var(--muted);font-size:.9rem}
.ftr-brand{font-weight:800;color:var(--green);font-size:1.05rem;margin:0 0 6px}
.ftr-nav{display:flex;gap:14px;flex-wrap:wrap;margin:12px 0}.ftr-nav a{color:var(--muted)}
.ftr-note{font-size:.8rem;margin:10px 0 0}
.share{margin:18px 0 0;padding:16px;background:var(--panel);border:1px solid var(--line);border-radius:var(--r)}
.share-line{text-align:center;font-weight:800;color:var(--green);margin:0 0 14px;font-size:1.05rem}
.share-btns{display:flex;flex-wrap:wrap;gap:10px;justify-content:center}
.sh{width:46px;height:46px;border-radius:12px;display:inline-flex;align-items:center;justify-content:center;border:0;cursor:pointer;background:var(--soft);color:#fff;transition:transform .12s ease,opacity .12s ease}
.sh:hover{transform:translateY(-2px);opacity:.92}
.sh svg{width:24px;height:24px;fill:currentColor;display:block}
.sh-fb{background:#1877F2}.sh-wa{background:#25D366}.sh-tg{background:#229ED9}.sh-x{background:#000}.sh-ms{background:#0084FF}
.sh-cp,.sh-nat{background:var(--green)}
.share-ok{text-align:center;color:var(--green);font-size:.85rem;margin:8px 0 0;min-height:1.2em}
.ftr-credit{display:flex;align-items:center;gap:8px;justify-content:center;flex-wrap:wrap;color:var(--muted);font-size:.85rem;margin:14px 0 0}
.ftr-wa{display:inline-flex;width:20px;height:20px;color:#25D366}
.ftr-wa svg{width:18px;height:18px;fill:currentColor}
@media(max-width:520px){.sh{width:42px;height:42px}}
@media(max-width:520px){body{font-size:16px}.grid{grid-template-columns:repeat(auto-fill,minmax(128px,1fr));gap:8px}.nav{gap:10px;font-size:.88rem}}
"""

JS = r"""(function(){'use strict';var $=function(s,r){return (r||document).querySelector(s)},$$=function(s,r){return [].slice.call((r||document).querySelectorAll(s))};
var la=$('#liveAudio'),lp=$('#livePlay'),ls=$('#liveStatus'),ln=$('#liveNow');
function st(t){if(ls)ls.textContent=t||''}
function play(){if(!la)return;var p=la.play();if(p&&p.catch)p.catch(function(){st('تعذر تشغيل البث الآن. جرّب مصدراً آخر أو أعد المحاولة بعد لحظات.')})}
if(la&&lp){lp.addEventListener('click',function(){if(la.paused){st('جارٍ الاتصال بالبث…');play()}else{la.pause()}});
la.addEventListener('playing',function(){lp.textContent='إيقاف مؤقت';st('يعمل الآن — البث حي ومستمر.')});
la.addEventListener('pause',function(){lp.textContent='استمع الآن';st('')});
la.addEventListener('error',function(){st('تعذر تشغيل البث الآن. جرّب مصدراً آخر من الأزرار بالأسفل.');lp.textContent='استمع الآن'});
la.addEventListener('waiting',function(){st('جارٍ التحميل…')})}
$$('[data-stream]').forEach(function(b){b.addEventListener('click',function(){$$('[data-stream]').forEach(function(x){x.classList.remove('is-active')});b.classList.add('is-active');if(ln)ln.textContent=b.textContent;if(la){la.src=b.getAttribute('data-stream');la.load();st('جارٍ الاتصال بالبث…');play()}})});
var au=$('#quranAudio');
if(au){var bs=$$('.rec-btn[data-src]'),nr=$('#nowReciter'),dl=$('#dlLink');
var pick=function(b,auto){bs.forEach(function(x){x.classList.remove('is-active');x.setAttribute('aria-pressed','false')});b.classList.add('is-active');b.setAttribute('aria-pressed','true');
var src=b.getAttribute('data-src');if(au.getAttribute('src')!==src)au.src=src;if(nr)nr.textContent=b.getAttribute('data-name');if(dl)dl.href=src;
try{localStorage.setItem('mn-reciter',b.getAttribute('data-slug'))}catch(e){}
if(auto){au.load();var p=au.play();if(p&&p.catch)p.catch(function(){})}};
bs.forEach(function(b){b.setAttribute('aria-pressed',b.classList.contains('is-active')?'true':'false');b.addEventListener('click',function(){pick(b,true)})});
var q=new URLSearchParams(location.search).get('reciter');if(!q){try{q=localStorage.getItem('mn-reciter')}catch(e){}}
if(q){var t=bs.filter(function(b){return b.getAttribute('data-slug')===q})[0];if(t)pick(t,false)}}
var inp=$('#q'),grid=$('#surahGrid');
if(inp&&grid){var norm=function(s){return (s||'').replace(/[\u064B-\u0652\u0670\u0640]/g,'').replace(/[\u0623\u0625\u0622\u0671]/g,'\u0627').replace(/\u0649/g,'\u064A').replace(/\u0629/g,'\u0647').replace(/\s+/g,' ').trim()};
var cs=$$('.card',grid).map(function(c){return {el:c,name:norm(c.getAttribute('data-name')),num:c.getAttribute('data-num')}}),no=$('#noRes');
var filt=function(v){var t=norm(v),d=(v||'').replace(/[\u0660-\u0669]/g,function(x){return '\u0660\u0661\u0662\u0663\u0664\u0665\u0666\u0667\u0668\u0669'.indexOf(x)}).trim(),sh=0;
cs.forEach(function(c){var ok=!t||c.name.indexOf(t)>-1||(d&&c.num===d);c.el.hidden=!ok;if(ok)sh++});if(no)no.hidden=sh>0};
inp.addEventListener('input',function(){filt(inp.value)});var pq=new URLSearchParams(location.search).get('q');if(pq){inp.value=pq;filt(pq)}}
var sb=document.querySelector('.share'),cpb=document.querySelector('[data-copy]');
function cpDone(){var o=document.querySelector('.share-ok');if(o){o.textContent='تم نسخ الرابط';setTimeout(function(){o.textContent=''},2500)}}
function cpFallback(u){var t=document.createElement('textarea');t.value=u;t.style.position='fixed';t.style.opacity='0';document.body.appendChild(t);t.select();try{document.execCommand('copy');cpDone()}catch(e){}document.body.removeChild(t)}
if(cpb){cpb.addEventListener('click',function(){var u=cpb.getAttribute('data-copy');if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(u).then(cpDone,function(){cpFallback(u)})}else{cpFallback(u)}})}
var nat=document.querySelector('.sh-nat');
if(nat&&navigator.share){nat.hidden=false;nat.addEventListener('click',function(){var t=(sb&&sb.getAttribute('data-text'))||document.title;navigator.share({title:document.title,text:t,url:location.href}).catch(function(){})})}
})();
"""

SVG = r"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" role="img" aria-label="مصحف النور"><rect width="64" height="64" rx="14" fill="#0f5132"/><circle cx="32" cy="32" r="18" fill="none" stroke="#b08d57" stroke-width="2.5"/><path d="M32 16l3.6 9.6L45 29l-9.4 3.4L32 42l-3.6-9.6L19 29l9.4-3.4z" fill="#f2e8d6"/><circle cx="32" cy="32" r="3.4" fill="#0f5132"/></svg>
"""

AR = str.maketrans("0123456789", "٠١٢٣٤٥٦٧٨٩")

def ar(n):
    return str(n).translate(AR)

def ayat(n):
    if n == 1: return "آية واحدة"
    if n == 2: return "آيتان"
    if 3 <= n <= 10: return "%s آيات" % ar(n)
    return "%s آية" % ar(n)

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "mushaf-alnoor/1.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode("utf-8"))

RECITERS = [
    ("مشاري العفاسي", "alafasy", "https://cdn.mp3quran.net/audio/mishary-alafasy/r1/"),
    ("عبد الرحمن السديس", "sudais", "https://cdn.mp3quran.net/audio/abdulrahman-sudais/r1/"),
    ("ماهر المعيقلي", "muaiqly", "https://cdn.mp3quran.net/audio/maher-muaiqly/r1/"),
    ("سعد الغامدي", "ghamdi", "https://cdn.mp3quran.net/audio/saad-ghamdi/r1/"),
    ("أحمد العجمي", "ajmi", "https://cdn.mp3quran.net/audio/ahmad-ajmi/r1/"),
    ("عبد الباسط عبد الصمد", "basit", "https://cdn.mp3quran.net/audio/abdulbasit-abdulsamad/r3/"),
    ("محمد صديق المنشاوي", "minshawi", "https://cdn.mp3quran.net/audio/muhammad-minshawi/r1/"),
    ("محمود خليل الحصري", "husary", "https://cdn.mp3quran.net/audio/mahmoud-husary/r1/"),
    ("أبو بكر الشاطري", "shatri", "https://cdn.mp3quran.net/audio/abubakr-shatri/r1/"),
    ("ياسر الدوسري", "yasser", "https://cdn.mp3quran.net/audio/yasser-dosari/r1/"),
    ("سعود الشريم", "shuraim", "https://cdn.mp3quran.net/audio/saud-shuraim/r1/"),
    ("محمد أيوب", "ayyub", "https://cdn.mp3quran.net/audio/muhammad-ayyub/r1/"),
]
STREAMS = [
    ("إذاعة القرآن الكريم - القاهرة", "https://n0e.radiojar.com/8s5u5tpdtwzuv"),
    ("إذاعة القرآن الكريم - السعودية", "https://stream.radiojar.com/0tpy1h0kxtzuv"),
    ("إذاعة الترتيل", "https://backup.qurango.net/radio/tarateel"),
]


SHARE_TEXT = "شارك الموقع واغتنم جبال من الحسنات"

def share_block(url):
    from urllib.parse import quote
    u = quote(url, safe="")
    t = quote(SHARE_TEXT, safe="")
    tw = quote(SHARE_TEXT + "\n" + url, safe="")
    return """<section class="share" aria-label="مشاركة الموقع" data-text="%s">
  <p class="share-line">%s</p>
  <div class="share-btns">
    <a class="sh sh-fb" href="https://www.facebook.com/sharer/sharer.php?u=%s" target="_blank" rel="noopener nofollow" aria-label="مشاركة على فيسبوك" title="فيسبوك"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M13.6 21v-7.3h2.5l.4-2.9h-2.9V9c0-.8.2-1.4 1.4-1.4h1.6V5c-.3 0-1.2-.1-2.3-.1-2.3 0-3.8 1.4-3.8 3.9v2H8v2.9h2.5V21h3.1z"/></svg></a>
    <a class="sh sh-wa" href="https://wa.me/?text=%s" target="_blank" rel="noopener nofollow" aria-label="مشاركة على واتساب" title="واتساب"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3.2a8.8 8.8 0 0 0-7.5 13.4L3.2 20.8l4.3-1.3A8.8 8.8 0 1 0 12 3.2zm4.1 12c-.2.5-1 1-1.4 1.1-.4.1-.9.1-1.5-.1-.4-.1-.9-.3-1.5-.6-2.6-1.2-4.3-3.8-4.4-4-.1-.2-1-1.3-1-2.5 0-1.2.6-1.8.9-2.1.2-.2.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.8 1.8c.1.2 0 .4-.1.5l-.3.4c-.1.1-.3.3-.1.6.2.3.7 1.2 1.6 1.9 1.1.9 1.6 1 1.9 1.1.2.1.4.1.6-.1l.8-.9c.2-.2.3-.2.5-.1l1.8.9c.2.1.4.2.4.3.1.1.1.6-.1 1z"/></svg></a>
    <a class="sh sh-tg" href="https://t.me/share/url?url=%s&amp;text=%s" target="_blank" rel="noopener nofollow" aria-label="مشاركة على تيليجرام" title="تيليجرام"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M21.9 4.3 2.9 11.6c-1 .4-1 1.3-.2 1.6l4.6 1.4 1.8 5.5c.2.6.6.7 1.1.3l2.6-2 4.7 3.5c.6.4 1.1.2 1.3-.6l3.3-15.4c.2-.9-.3-1.3-1.2-1zM9.7 14.4l-.4 3.1-1.2-3.9 8.6-5.4-7 6.2z"/></svg></a>
    <a class="sh sh-x" href="https://twitter.com/intent/tweet?url=%s&amp;text=%s" target="_blank" rel="noopener nofollow" aria-label="مشاركة على إكس" title="إكس"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M17.5 3h3l-6.6 7.5L21.7 21h-5.4l-4.2-5.5L7 21H4l7-8L2.6 3h5.5l3.8 5L17.5 3zm-1 16h1.5L7.6 4.6H6L16.5 19z"/></svg></a>
    <a class="sh sh-ms" href="https://www.facebook.com/dialog/send?app_id=291494419107518&amp;link=%s&amp;redirect_uri=%s" target="_blank" rel="noopener nofollow" aria-label="مشاركة على ماسنجر" title="ماسنجر"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3C6.5 3 2.5 6.9 2.5 12c0 2.8 1.3 5.3 3.3 6.9v3l3-1.6c.9.2 1.9.4 2.9.4 5.5 0 9.5-3.9 9.5-9S17.5 3 12 3zm1 11.5-2.4-2.5-4.6 2.5 5-5.3 2.4 2.5 4.6-2.5-5 5.3z"/></svg></a>
    <button class="sh sh-cp" type="button" data-copy="%s" aria-label="نسخ الرابط" title="نسخ الرابط"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 3h9a2 2 0 0 1 2 2v12h-2V5H9V3zM5 7h9a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V9a2 2 0 0 1 2-2z"/></svg></button>
    <button class="sh sh-nat" type="button" hidden aria-label="مشاركة عبر الهاتف" title="مشاركة"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3l4 4h-2.5v6h-3V7H8l4-4zM5 12h3v7h8v-7h3v9H5v-9z"/></svg></button>
  </div>
  <p class="share-ok" role="status" aria-live="polite"></p>
</section>""" % (SHARE_TEXT, SHARE_TEXT, u, tw, u, t, u, t, u, u, url)

def audio(server, n):
    return server + "%03d.mp3" % n

chapters = get("https://api.quran.com/api/v4/chapters?language=ar")["chapters"]
verses = get("https://api.quran.com/api/v4/quran/verses/uthmani")["verses"]
by_s = {}
for v in verses:
    s, a = v["verse_key"].split(":")
    by_s.setdefault(int(s), []).append((int(a), v["text_uthmani"]))
for k in by_s:
    by_s[k].sort()
BISMILLAH = by_s[1][0][1]

NAV = """<header class="hdr"><div class="wrap hdr-in">
<a class="brand" href="index.html"><span class="brand-mark" aria-hidden="true">۞</span><span>مصحف النور</span></a>
<nav class="nav" aria-label="التنقل"><a href="index.html">الرئيسية</a><a href="index.html#surahs">السور</a><a href="reciters.html">القراء</a><a href="live.html">البث المباشر</a><a href="about.html">عن الموقع</a></nav>
</div></header>"""

FOOTER = """<footer class="ftr"><div class="wrap">
<p class="ftr-brand">مصحف النور</p>
<p>القرآن الكريم كاملاً بصوت اثني عشر قارئاً، وبث مباشر لإذاعة القرآن الكريم.</p>
<nav class="ftr-nav" aria-label="روابط"><a href="index.html">الرئيسية</a><a href="reciters.html">القراء</a><a href="live.html">البث المباشر</a><a href="about.html">عن الموقع ومصادر الملفات</a></nav>
<p class="ftr-credit">الموقع من عمل مصطفى يوسف، صدقة جارية لي ولكم
<a class="ftr-wa" href="https://wa.me/201152876419?text=%D8%A7%D9%84%D8%B3%D9%84%D8%A7%D9%85%20%D8%B9%D9%84%D9%8A%D9%83%D9%85%D8%8C%20%D9%88%D8%B5%D9%84%D8%AA%D9%86%D9%8A%20%D8%B5%D9%81%D8%AD%D8%A9%20%D9%85%D8%B5%D8%AD%D9%81%20%D8%A7%D9%84%D9%86%D9%88%D8%B1%20%D9%88%D8%A3%D8%AD%D8%A8%D8%A8%D8%AA%20%D8%A3%D8%B3%D8%A3%D9%84%20%D8%B9%D9%86%D9%87%D8%A7" target="_blank" rel="noopener" aria-label="واتساب مصطفى يوسف" title="واتساب"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3.2a8.8 8.8 0 0 0-7.5 13.4L3.2 20.8l4.3-1.3A8.8 8.8 0 1 0 12 3.2zm4.1 12c-.2.5-1 1-1.4 1.1-.4.1-.9.1-1.5-.1-.4-.1-.9-.3-1.5-.6-2.6-1.2-4.3-3.8-4.4-4-.1-.2-1-1.3-1-2.5 0-1.2.6-1.8.9-2.1.2-.2.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.8 1.8c.1.2 0 .4-.1.5l-.3.4c-.1.1-.3.3-.1.6.2.3.7 1.2 1.6 1.9 1.1.9 1.6 1 1.9 1.1.2.1.4.1.6-.1l.8-.9c.2-.2.3-.2.5-.1l1.8.9c.2.1.4.2.4.3.1.1.1.6-.1 1z"/></svg></a></p>
<p class="ftr-note">نص المصحف بالرسم العثماني من مشروع quran.com (نص مجمع الملك فهد). التلاوات من mp3quran.net. الموقع مجاني ولا يجمع بيانات الزوار.</p>
</div></footer><script src="app.js" defer></script></body></html>"""

AD = """<div class="ad-slot" role="complementary" aria-label="مساحة إعلانية"><span class="ad-label">مساحة إعلانية</span>
<!-- لتفعيل الإعلانات لاحقاً: ضع كود الشبكة هنا (إعلانات نصية أو صور فقط، بدون فيديو).
<ins class="adsbygoogle" style="display:block" data-ad-client="ca-pub-XXXXXXXXXXXXXXXX" data-ad-slot="0000000000" data-ad-format="auto" data-full-width-responsive="true"></ins>
<script>(adsbygoogle = window.adsbygoogle || []).push({});</script>
--></div>"""

def head(title, desc, canon, extra=""):
    e = title.replace('"', "&quot;")
    d = desc.replace('"', "&quot;")
    return """<!doctype html>
<html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s</title><meta name="description" content="%s"><link rel="canonical" href="%s">
<meta name="robots" content="index,follow,max-snippet:-1,max-image-preview:large"><meta name="google-site-verification" content="S1PMT6gAosnhX3J5_bMEc-rDlFxIAj620013dOtwuW8"><meta name="google-site-verification" content="rUu0c6MG6V7epNjP9KNAwfU4qnzrEYPfzQoPN8ncvus"><meta name="theme-color" content="#0f5132">
<meta property="og:type" content="website"><meta property="og:site_name" content="%s"><meta property="og:locale" content="ar_AR">
<meta property="og:title" content="%s"><meta property="og:description" content="%s"><meta property="og:url" content="%s">
<meta property="og:image" content="og.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="مصحف النور - القرآن الكريم كاملاً"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="og.jpg"><link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="alternate" hreflang="ar" href="%s"><link rel="stylesheet" href="style.css">%s</head><body>
""" % (e, d, canon, SITE, e, d, canon, canon, extra)

def page(title, desc, canon, body, extra="", lds=()):
    out = head(title, desc, canon, extra) + NAV + '<main id="main">' + body + '</main>'
    for ld in lds:
        out += '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>'
    return out + FOOTER

def write(name, text):
    path = os.path.join(OUT, name)
    os.makedirs(os.path.dirname(path), exist_ok=True) if os.path.dirname(path) else None
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)

if os.path.isdir(OUT):
    shutil.rmtree(OUT)
os.makedirs(OUT)

# ---------------- home
cards = "".join(
    '<a class="card" href="surah-%03d.html" data-num="%d" data-name="%s"><span class="card-num">%s</span><span class="card-name">%s</span><span class="card-meta">%s · %s</span></a>'
    % (c["id"], c["id"], c["name_arabic"], ar(c["id"]), c["name_arabic"], ayat(c["verses_count"]),
       "مكية" if c["revelation_place"] == "makkah" else "مدنية") for c in chapters)
recs = "".join('<a class="card card-rec" href="reciter-%s.html"><span class="card-name">%s</span><span class="card-meta">١١٤ سورة · حفص عن عاصم</span></a>' % (s, n) for n, s, _ in RECITERS)

home = """
<section class="hero"><div class="wrap">
<h1>القرآن الكريم كاملاً بصوت أشهر القراء</h1>
<p class="lead">١١٤ سورة، ١٢ قارئاً، وبث مباشر لإذاعة القرآن الكريم. مجاناً، بدون تسجيل، ويعمل على أي هاتف.</p>
<div class="live-card"><div class="live-info"><span class="live-dot" aria-hidden="true"></span><div><strong>إذاعة القرآن الكريم — بث مباشر</strong><span class="live-sub">يعمل ٢٤ ساعة طوال السنة</span></div></div>
<button id="livePlay" class="btn-live" type="button">استمع الآن</button><audio id="liveAudio" preload="none" src="%s"></audio></div>
<p id="liveStatus" class="live-status" role="status" aria-live="polite"></p></div></section>
<section class="wrap sec"><div style="max-width:980px;margin:0 auto;padding:0 16px">%s</div></section>
<section class="wrap sec" id="surahs"><div class="sec-head"><h2>سور القرآن الكريم</h2><p class="sec-sub">اضغط على أي سورة للاستماع والتلاوة بصوت القارئ الذي تختاره، أو لتحميلها mp3.</p></div>
<label class="srch"><span class="srch-lbl">ابحث</span><input id="q" type="search" placeholder="اسم السورة أو رقمها، مثال: الكهف" autocomplete="off"></label>
<div class="grid" id="surahGrid">%s</div><p id="noRes" class="no-res" hidden>لا توجد سورة بهذا الاسم.</p></section>
%s
<section class="wrap sec" id="reciters"><div class="sec-head"><h2>القراء</h2><p class="sec-sub">المصحف كامل برواية حفص عن عاصم بصوت كل قارئ.</p></div><div class="grid grid-rec">%s</div></section>
<section class="wrap sec"><div class="info-box"><h2>عن المكتبة والبث</h2><p>نص المصحف مأخوذ من مشروع quran.com بنص مجمع الملك فهد (الرسم العثماني)، والتلاوات من خدمة mp3quran.net. البث المباشر يعمل من مصدر إذاعي مجاني ولا يحتاج تسجيلاً. الموقع صفحات ثابتة على استضافة مجانية، ولهذا يظل شغالاً طول السنة بدون اشتراك.</p><p><a href="about.html">تفاصيل المصادر والسياسة الكاملة</a></p></div></section>
""" % (STREAMS[0][1], share_block(BASE), cards, AD, recs)

home_ld = [
 {"@context":"https://schema.org","@type":"WebSite","name":SITE,"url":BASE,"inLanguage":"ar",
  "description":"مكتبة القرآن الكريم كاملاً بصوت ١٢ قارئاً مع بث مباشر لإذاعة القرآن الكريم.",
  "potentialAction":{"@type":"SearchAction","target":{"@type":"EntryPoint","urlTemplate":BASE+"index.html?q={search_term_string}"},"query-input":"required name=search_term_string"}},
 {"@context":"https://schema.org","@type":"CollectionPage","name":"فهرس سور القرآن الكريم","url":BASE,"inLanguage":"ar",
  "hasPart":[{"@type":"WebPage","name":"سورة "+c["name_arabic"],"url":BASE+"surah-%03d.html"%c["id"]} for c in chapters]},
]
write("index.html", page("القرآن الكريم كامل mp3 بصوت ١٢ قارئاً + إذاعة القرآن الكريم بث مباشر",
    "استمع للقرآن الكريم كاملاً بصوت مشاري العفاسي والسديس والمعيقلي وعبد الباسط والمنشاوي وغيرهم، مع نص المصحف بالرسم العثماني وبث مباشر لإذاعة القرآن الكريم يعمل ٢٤ ساعة مجاناً.",
    BASE, home, '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>', home_ld))

# ---------------- surah pages
for ch in chapters:
    n = ch["id"]; name = ch["name_arabic"]
    place = "مكية" if ch["revelation_place"] == "makkah" else "مدنية"
    vs = by_s[n]
    u0 = audio(RECITERS[0][2], n)
    btns = "".join('<button type="button" class="rec-btn%s" data-slug="%s" data-src="%s" data-name="%s">%s</button>'
                   % (" is-active" if i == 0 else "", s, audio(srv, n), nm, nm) for i, (nm, s, srv) in enumerate(RECITERS))
    dls = "".join('<li><a href="%s" download>%s <span class="dl-size">mp3</span></a></li>' % (audio(srv, n), nm) for nm, s, srv in RECITERS)
    bism = "" if n in (1, 9) else '<p class="bismillah">%s</p>' % BISMILLAH
    ayat_html = " ".join('<span class="ayah" id="a%d">%s <span class="ayah-num" aria-label="الآية %s">﴿%s﴾</span></span>' % (i, t, ar(i), ar(i)) for i, t in vs)
    prev = '<a class="pg" href="surah-%03d.html">‹ سورة %s</a>' % (n-1, chapters[n-2]["name_arabic"]) if n > 1 else "<span></span>"
    nxt = '<a class="pg" href="surah-%03d.html">سورة %s ›</a>' % (n+1, chapters[n]["name_arabic"]) if n < 114 else "<span></span>"
    body = """
<nav class="crumbs wrap" aria-label="مسار التصفح"><a href="index.html">الرئيسية</a> <span aria-hidden="true">›</span> <span>سورة %(name)s</span></nav>
<section class="wrap sec"><h1>سورة %(name)s</h1><p class="sub">%(place)s · %(cnt)s · ترتيب النزول %(order)s</p>
<div class="player"><div class="now"><span class="now-label">التلاوة بصوت</span> <strong id="nowReciter">%(r0)s</strong></div>
<audio id="quranAudio" controls preload="none" src="%(u0)s"></audio>
<div class="rec-picker" role="group" aria-label="اختر القارئ">%(btns)s</div>
<div class="player-foot"><a id="dlLink" class="btn-dl" href="%(u0)s" download>تحميل سورة %(name)s mp3</a><span class="hint">يعمل بدون تحميل تطبيق · جودة عالية</span></div></div>
%(share)s
%(ad)s
<section class="mushaf-wrap" aria-label="نص سورة %(name)s بالرسم العثماني"><h2 class="h2-small">نص سورة %(name)s</h2>%(bism)s<p class="mushaf">%(ayat)s</p></section>
<section class="sec"><h2 class="h2-small">تحميل سورة %(name)s بصوت كل القراء</h2><ul class="dl-list">%(dls)s</ul></section>
<nav class="pager" aria-label="التنقل بين السور">%(prev)s<a class="pg pg-home" href="index.html">فهرس السور</a>%(next)s</nav>
</section>""" % dict(name=name, place=place, cnt=ayat(ch["verses_count"]), order=ar(ch["revelation_order"]),
                     r0=RECITERS[0][0], u0=u0, btns=btns, ad=AD, share=share_block(BASE + "surah-%03d.html" % n), bism=bism, ayat=ayat_html, dls=dls, prev=prev, next=nxt)
    lds = [
      {"@context":"https://schema.org","@type":"AudioObject","name":"سورة %s كاملة mp3" % name,
       "description":"سورة %s من القرآن الكريم كاملة بصوت مشاري العفاسي و%d قارئاً آخرين، برواية حفص عن عاصم." % (name, len(RECITERS)-1),
       "contentUrl":u0,"encodingFormat":"audio/mpeg","inLanguage":"ar",
       "isPartOf":{"@type":"CollectionPage","name":"مصحف النور — القرآن الكريم كاملاً","url":BASE}},
      {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
        {"@type":"ListItem","position":1,"name":"الرئيسية","item":BASE},
        {"@type":"ListItem","position":2,"name":"سورة "+name,"item":BASE+"surah-%03d.html"%n}]},
    ]
    write("surah-%03d.html" % n, page("سورة %s mp3 كاملة بصوت ١٢ قارئاً — استماع وتحميل" % name,
        "استمع إلى سورة %s كاملة mp3 بصوت مشاري العفاسي والسديس والمعيقلي والمنشاوي وعبد الباسط، مع نص السورة بالرسم العثماني. سورة %s عدد آياتها %s." % (name, place, ch["verses_count"]),
        BASE + "surah-%03d.html" % n, body,
        '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Amiri+Quran&display=swap" rel="stylesheet">',
        lds))

# ---------------- live
stream_btns = "".join('<button type="button" class="rec-btn%s" data-stream="%s">%s</button>' % (" is-active" if i == 0 else "", u, l) for i, (l, u) in enumerate(STREAMS))
live_body = """
<section class="wrap sec"><h1>إذاعة القرآن الكريم — بث مباشر</h1>
<p class="lead">تلاوة متواصلة على مدار ٢٤ ساعة، بدون تسجيل وبدون تطبيق. اضغط استمع واترك الصفحة مفتوحة.</p>
<div class="player live-player"><div class="now"><span class="live-dot" aria-hidden="true"></span> <strong id="liveNow">%s</strong></div>
<div class="live-controls"><button id="livePlay" class="btn-live btn-big" type="button">استمع الآن</button><audio id="liveAudio" preload="none" src="%s"></audio></div>
<p id="liveStatus" class="live-status" role="status" aria-live="polite"></p>
<div class="rec-picker" role="group" aria-label="اختر مصدر البث">%s</div>
<p class="hint">لو توقف البث، اختر مصدراً آخر من الأزرار فوق. كلها بث حي مستمر.</p></div>
%s
<section class="sec"><h2>كيف تستمع للبث على الهاتف؟</h2><ul class="bullets">
<li>افتح الصفحة في متصفح الهاتف واضغط «استمع الآن»؛ يكفي أن تترك التبويب مفتوحاً.</li>
<li>على أندرويد يمكنك متابعة الاستماع بعد قفل الشاشة من إشعار المشغّل.</li>
<li>على آيفون يستمر التشغيل ما دام المتصفح في المقدمة أو الشاشة مقفلة حسب إعدادات النظام.</li>
<li>الاستهلاك من باقة البيانات يعتمد على مدة الاستماع؛ استخدم واي فاي لتوفير الباقة.</li></ul></section>
<section class="sec"><h2>هل تريد سورة معينة بدل البث؟</h2><p>كل سور القرآن الكريم متاحة للاستماع والتحميل بصوت ١٢ قارئاً من <a href="index.html">فهرس السور</a>.</p></section>
</section>""" % (STREAMS[0][0], STREAMS[0][1], stream_btns, AD)
write("live.html", page("إذاعة القرآن الكريم بث مباشر ٢٤ ساعة — استمع الآن مجاناً",
    "بث مباشر لإذاعة القرآن الكريم من القاهرة يعمل ٢٤ ساعة، مع مصادر بث بديلة لو توقف المصدر الأساسي. بدون تسجيل وبدون تطبيق.",
    BASE + "live.html", live_body, "", [
      {"@context":"https://schema.org","@type":"RadioBroadcastService","name":"إذاعة القرآن الكريم - بث مباشر",
       "broadcastDisplayName":"إذاعة القرآن الكريم","inLanguage":"ar","areaServed":"EG","url":BASE+"live.html",
       "description":"بث مباشر متواصل لإذاعة القرآن الكريم على مدار اليوم."},
      {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
        {"@type":"ListItem","position":1,"name":"الرئيسية","item":BASE},
        {"@type":"ListItem","position":2,"name":"البث المباشر","item":BASE+"live.html"}]}]))

# ---------------- reciters
write("reciters.html", page("القراء — القرآن الكريم كاملاً بصوت ١٢ قارئاً",
    "قائمة القراء المتاحين على مصحف النور: مشاري العفاسي، السديس، المعيقلي، سعد الغامدي، العجمي، عبد الباسط، المنشاوي، الحصري، الشاطري، ياسر الدوسري، الشريم، ومحمد أيوب.",
    BASE + "reciters.html",
    '<section class="wrap sec"><h1>القراء</h1><p class="lead">المصحف كاملاً برواية حفص عن عاصم بصوت كل قارئ: ١١٤ سورة لكل قارئ، استماع وتحميل.</p><div class="grid grid-rec">%s</div></section>%s' % (recs, AD)))

for nm, slug, srv in RECITERS:
    rows = "".join('<tr><td class="t-num">%s</td><td><a href="surah-%03d.html?reciter=%s">%s</a></td><td class="t-meta">%s</td><td><a class="t-dl" href="%s" download>mp3</a></td></tr>'
                   % (ar(c["id"]), c["id"], slug, c["name_arabic"], ayat(c["verses_count"]), audio(srv, c["id"])) for c in chapters)
    body = """
<nav class="crumbs wrap" aria-label="مسار التصفح"><a href="index.html">الرئيسية</a> <span aria-hidden="true">›</span> <a href="reciters.html">القراء</a> <span aria-hidden="true">›</span> <span>%(nm)s</span></nav>
<section class="wrap sec"><h1>القرآن الكريم كاملاً بصوت %(nm)s</h1>
<p class="lead">١١٤ سورة برواية حفص عن عاصم. اضغط على اسم السورة للاستماع إليها بصوت القارئ، أو حمّلها mp3 مباشرة.</p>
%(ad)s
<div class="table-wrap"><table class="tbl"><caption class="sr-only">سور القرآن الكريم بصوت %(nm)s</caption>
<thead><tr><th scope="col">#</th><th scope="col">السورة</th><th scope="col">الآيات</th><th scope="col">تحميل</th></tr></thead>
<tbody>%(rows)s</tbody></table></div></section>""" % dict(nm=nm, ad=AD, rows=rows)
    write("reciter-%s.html" % slug, page("القرآن الكريم كاملاً بصوت %s mp3 — ١١٤ سورة" % nm,
        "استمع وحمّل كل سور القرآن الكريم بصوت %s برواية حفص عن عاصم، ١١٤ سورة كاملة بجودة عالية." % nm,
        BASE + "reciter-%s.html" % slug, body))

# ---------------- about + 404
about = """
<section class="wrap sec"><h1>عن الموقع</h1>
<p class="lead">مصحف النور موقع مجاني للقرآن الكريم: نص المصحف كاملاً، وتلاوات بصوت اثني عشر قارئاً، وبث مباشر لإذاعة القرآن الكريم.</p>
<h2>المصادر</h2><ul class="bullets">
<li><strong>نص المصحف:</strong> الرسم العثماني من واجهة quran.com، وهو نص مصحف مجمع الملك فهد لطباعة المصحف الشريف (رواية حفص عن عاصم). لم يُكتب أي حرف يدوياً.</li>
<li><strong>التلاوات:</strong> ملفات mp3 من خدمة mp3quran.net بصيغة سورة كاملة لكل قارئ، وتُشغَّل من خوادمهم مباشرة.</li>
<li><strong>البث المباشر:</strong> بث حي مستمر لإذاعة القرآن الكريم، مع مصادر بديلة من خدمات بث عامة.</li></ul>
<h2>لماذا الموقع مجاني ويظل شغالاً؟</h2><p>الموقع صفحات ثابتة (HTML) بدون قاعدة بيانات وبدون سيرفر يعمل طوال الوقت، مستضافة على استضافة ثابتة مجانية. الملفات الصوتية تُشغَّل من خوادم mp3quran.net مباشرة، فلا نتحمّل تكلفة تخزينها. لذلك لا توجد اشتراكات ولا رسوم شهرية.</p>
<h2>الإعلانات</h2><p>قد تُضاف لاحقاً إعلانات نصية أو صور بسيطة، بشرط ألا تكون إعلانات فيديو، وألا تغطي نص التلاوة، وألا تكون كثيرة: موضع أو موضعان في الصفحة فقط. المساحات محجوزة في التصميم ولا تؤثر على سرعة الصفحة.</p>
<h2>الخصوصية</h2><p>لا يوجد تسجيل ولا حسابات ولا نطلب بريداً. لا نستخدم ملفات تعريف ارتباط خاصة بنا. إن فُعّلت إعلانات لاحقاً فقد تستخدم شبكة الإعلانات ملفاتها الخاصة، وسنذكر ذلك في هذه الصفحة قبل التفعيل.</p>
<h2>ملاحظات</h2><p>الموقع غير تابع رسمياً لأي جهة أو إذاعة، وهو جهد فردي لنشر القرآن. نص المصحف والتلاوات ملك أصحابها ومصادرها المذكورة.</p>
<p>الملفات الصوتية تُبث من خوادم خارجية؛ لو توقف مصدر منها مؤقتاً جرّب قارئاً آخر أو المصدر البديل في صفحة البث.</p></section>"""
write("about.html", page("عن الموقع والمصادر — مصحف النور",
    "مصحف النور: موقع مجاني للقرآن الكريم كاملاً بصوت ١٢ قارئاً وبث مباشر لإذاعة القرآن الكريم. تفاصيل المصادر والخصوصية وسياسة الإعلانات.",
    BASE + "about.html", about))
write("404.html", page("الصفحة غير موجودة — مصحف النور", "الصفحة غير موجودة.", BASE + "404.html",
    '<section class="wrap sec center"><h1>الصفحة غير موجودة</h1><p class="lead">الرابط الذي فتحته غير صحيح أو تغيّر.</p><p><a class="btn-dl" href="index.html">اذهب إلى فهرس السور</a></p></section>'))

# ---------------- sitemap + robots
urls = [(BASE, "1.0"), (BASE + "live.html", "0.9"), (BASE + "reciters.html", "0.7"), (BASE + "about.html", "0.3")]
urls += [(BASE + "reciter-%s.html" % s, "0.6") for _, s, _ in RECITERS]
urls += [(BASE + "surah-%03d.html" % c["id"], "0.8") for c in chapters]
sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
sm += ["  <url><loc>%s</loc><changefreq>monthly</changefreq><priority>%s</priority></url>" % (u, p) for u, p in urls]
sm.append("</urlset>")
write("sitemap.xml", "\n".join(sm) + "\n")
write("robots.txt", "User-agent: *\nAllow: /\n\nSitemap: %ssitemap.xml\n" % BASE)
write(".nojekyll", "")

# ---------------- assets
try:
    _req = urllib.request.Request("https://quran-noor-bsl.pages.dev/og.jpg", headers={"User-Agent": "mushaf-alnoor/1.0"})
    with urllib.request.urlopen(_req, timeout=30) as _r:
        open(os.path.join(OUT, "og.jpg"), "wb").write(_r.read())
except Exception as _e:
    print("og image skipped:", _e)
write("style.css", CSS)
write("app.js", JS)
write("favicon.svg", SVG)

print("built %d files into %s" % (len(os.listdir(OUT)), OUT))
