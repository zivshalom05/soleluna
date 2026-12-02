import segno
lines=["BEGIN:VCARD","VERSION:3.0","N:Shalom;Ziv","FN:Ziv Shalom","ORG:ITAY System","TITLE:Founder\\, Inventor & CEO","TEL;TYPE=CELL:+972524757573","EMAIL:Zivshalom03@gmail.com","END:VCARD"]
qr = segno.make("\n".join(lines), error="l").svg_data_uri(scale=10, border=0, dark="#0B1A30", light=None)
html = r'''<title>Ziv Shalom · ITAY</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Saira+Stencil+One&family=Barlow+Condensed:wght@500;700&family=Barlow:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500&display=swap">
<style>
/* Layout: one phone-width card column — photo masthead, identity, actions, contact rows, scan-to-save QR. */
:root{
  color-scheme: dark;
  --black:#07090D; --navy:#0B1A30; --navy-2:#13294A; --line:#22324C;
  --steel:#8FA2BC; --white:#FFFFFF; --paper:#F3F5F8;
  --f-mark:'Saira Stencil One', 'Arial Black', sans-serif;
  --f-head:'Barlow Condensed', 'Arial Narrow', sans-serif;
  --f-body:'Barlow', 'Helvetica Neue', Arial, sans-serif;
  --f-mono:'IBM Plex Mono', ui-monospace, Menlo, monospace;
}
*{box-sizing:border-box}
body{background:var(--black);color:var(--white);font-family:var(--f-body);
  padding-left:max(16px, env(safe-area-inset-left, 0px));padding-right:max(16px, env(safe-area-inset-right, 0px));padding-block:20px 40px}
.wrap{max-width:440px;margin:0 auto;display:flex;flex-direction:column;gap:14px}
.mono{font-family:var(--f-mono);text-transform:uppercase;letter-spacing:.16em;font-size:11px;color:var(--steel)}

.mast{position:relative;border-radius:10px;overflow:hidden;aspect-ratio:16/10;max-width:100%;background:var(--navy) url(hero.jpg) 70% 40%/cover no-repeat}
.mast::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(7,9,13,.95) 0%,rgba(7,9,13,.72) 42%,rgba(11,26,48,.05) 100%)}
.mast .in{position:absolute;inset:0;z-index:1;padding:22px;display:flex;flex-direction:column}
.kicker{display:flex;align-items:center;gap:8px}
.kicker::before{content:"";width:18px;height:1px;background:var(--steel)}
.lock{margin-top:14px;display:inline-flex;flex-direction:column;align-self:flex-start}
.lock .mark{font-family:var(--f-mark);font-size:clamp(52px,17vw,72px);line-height:.82}
.lock .sys{font-family:var(--f-head);font-weight:500;font-size:16px;margin-top:8px;display:flex;justify-content:space-between}
.mast .tag{margin-top:auto;font-size:14px;font-weight:500;line-height:1.35;max-width:22ch}

.id{background:var(--paper);color:var(--black);border-radius:10px;padding:20px 22px;display:flex;flex-direction:column;gap:6px}
.id h1{margin:0;font-family:var(--f-head);font-weight:700;font-size:34px;line-height:.95;letter-spacing:.02em;text-transform:uppercase}
.id .role{font-family:var(--f-mono);font-weight:500;font-size:11.5px;letter-spacing:.16em;color:var(--navy-2);text-transform:uppercase}
.id .role span{color:#A9B5C6;padding:0 .35em}

.save{display:flex;align-items:center;justify-content:center;gap:10px;min-height:52px;border-radius:10px;background:var(--white);color:var(--navy);
  font-family:var(--f-head);font-weight:700;font-size:19px;letter-spacing:.08em;text-transform:uppercase;text-decoration:none;border:0}
.save:focus-visible,.row button:focus-visible,.row a:focus-visible{outline:2px solid var(--steel);outline-offset:3px}
.save svg{width:20px;height:20px}

.rows{background:var(--navy);border-radius:10px;border:1px solid var(--line)}
.row{display:grid;grid-template-columns:1fr auto;align-items:center;gap:12px;padding:14px 18px}
.row + .row{border-top:1px solid var(--line)}
.row > div{min-width:0;display:flex;flex-direction:column;gap:3px}
.row a{color:var(--white);text-decoration:none;font-size:17px;font-weight:500;overflow-wrap:anywhere}
.row button{font-family:var(--f-mono);font-size:11px;letter-spacing:.14em;text-transform:uppercase;color:var(--white);background:transparent;
  border:1px solid var(--line);border-radius:6px;padding:8px 12px;cursor:pointer;min-width:76px}
.row button.ok{border-color:var(--steel);color:var(--steel)}

.qr{background:var(--paper);color:var(--black);border-radius:10px;padding:20px;display:grid;grid-template-columns:132px 1fr;gap:18px;align-items:center}
.qr img{width:132px;height:132px;max-width:100%;display:block}
.qr h2{margin:0 0 6px;font-family:var(--f-head);font-weight:700;font-size:20px;letter-spacing:.04em;text-transform:uppercase}
.qr p{margin:0;font-size:14px;line-height:1.45;color:#3A4558}
@media (max-width:360px){.qr{grid-template-columns:1fr}.qr img{margin:0 auto}}
footer{text-align:center;margin-top:6px}
</style>

<main class="wrap">
  <section class="mast" aria-label="ITAY System">
    <div class="in">
      <div class="kicker mono">Friendly-fire prevention</div>
      <div class="lock"><div class="mark">ITAY</div><div class="sys" id="sys" aria-label="System"><span>S</span><span>Y</span><span>S</span><span>T</span><span>E</span><span>M</span></div></div>
      <p class="tag">Preventing friendly fire in urban combat.</p>
    </div>
  </section>

  <section class="id">
    <h1>Ziv Shalom</h1>
    <div class="role">Founder<span>/</span>Inventor<span>/</span>CEO</div>
  </section>

  <section class="rows" aria-label="Contact details">
    <div class="row"><div><span class="mono">Email</span><a href="mailto:Zivshalom03@gmail.com" id="email">Zivshalom03@gmail.com</a></div><button type="button" id="copy-email" data-copy="Zivshalom03@gmail.com">Copy</button></div>
    <div class="row"><div><span class="mono">Phone</span><a href="tel:+972524757573" id="phone">+972 52-475-7573</a></div><button type="button" id="copy-phone" data-copy="+972524757573">Copy</button></div>
  </section>

  <section class="qr">
    <img src="__QR__" alt="QR code containing Ziv Shalom's contact card" width="132" height="132">
    <div><h2>Scan to save</h2><p>Point any phone camera at the code. It opens the contact card ready to add, no app needed.</p></div>
  </section>

  <footer class="mono">ITAY System · Patent pending</footer>
</main>

<script>
document.querySelectorAll('[data-copy]').forEach(function(b){
  b.addEventListener('click',function(){
    var t=b.getAttribute('data-copy');
    function done(){b.textContent='Copied';b.classList.add('ok');setTimeout(function(){b.textContent='Copy';b.classList.remove('ok')},1600)}
    function fallback(){var a=b.parentNode.querySelector('a');var r=document.createRange();r.selectNodeContents(a);var s=getSelection();s.removeAllRanges();s.addRange(r);b.textContent='Selected'}
    try{navigator.clipboard.writeText(t).then(done,fallback)}catch(e){fallback()}
  });
});
</script>
'''
open("index.html","w").write(html.replace("__QR__", qr))
