(()=>{
const root=new URL('./',document.currentScript.src),page=document.currentScript.dataset.page;
const current=page==='portal'?(new URLSearchParams(location.search).get('ver')||'inicio'):page;
if(page==='clasica'&&new URLSearchParams(location.search).get('preview')!=='1')return;
const links=[
 ['inicio','Starting Soon','?ver=inicio'],['gaming','Gaming','streamelements/casa-del-arbol/'],['petshop','Petshop','?ver=petshop'],['final','Ending Soon','?ver=final'],['canjes','Canjes','?ver=canjes'],['transiciones','Transiciones','?ver=transiciones'],
 ['alertas','Alertas','streamelements/'],['mascota','Mascota V4','streamelements/monito/preview.html'],['emotes','Emotes y emblemas','?ver=emotes'],['musica','Sonidos','?ver=musica'],['clasica','Versión clásica','widget/?preview=1'],['zip','Descargar 6 MP3','Reino-de-Cualquiera.zip'],['git','GitHub','https://github.com/TomasGerling/cualquiera98-twitch-alerts']];
const host=document.createElement('div');host.style.cssText='width:100%;flex:none;display:block;margin:0 auto 14px;max-width:1120px';const shadow=host.attachShadow({mode:'open'});
shadow.innerHTML=`<style>*{box-sizing:border-box}nav{padding:12px 14px;background:#181628;border:1px solid #403854;border-radius:12px;font:600 14px/1.3 system-ui;color:#fff0ce;text-align:left}header,section{display:flex;align-items:center;flex-wrap:wrap;gap:4px}header{justify-content:space-between;border-bottom:1px solid #38314d;margin-bottom:8px;padding-bottom:8px}a,button{font:inherit;color:#90ebce;text-decoration:none;background:none;border:0;border-radius:6px;padding:8px;cursor:pointer}header a{font:700 15px monospace;letter-spacing:1px;color:#ffda93}button{border:1px solid #665780;color:#fff0ce;font-size:13px}a:hover,button:hover{background:#37314a}a[aria-current]{background:#92eace;color:#151227}a:focus-visible,button:focus-visible{outline:2px solid #ffdb8c}@media(max-width:550px){nav{padding:9px;font-size:13px}a,button{padding:7px}header a{font-size:12px}}</style><nav aria-label="Demos del canal"><header><a href="${root.href}">✦ CUALQUIERA98</a><button type="button" aria-live="polite">Copiar enlace</button></header><section></section></nav>`;
for(const [key,title,path] of links){
 const a=document.createElement('a');a.textContent=title;a.href=new URL(path,root).href;
 if(key===current)a.setAttribute('aria-current','page');
 if(key==='zip')a.download='Reino-de-Cualquiera.zip';
 if(key==='git'){a.target='_blank';a.rel='noopener noreferrer'}
 shadow.querySelector('section').append(a)
}
const btn=shadow.querySelector('button');
btn.onclick=async()=>{try{await navigator.clipboard.writeText(location.href);btn.textContent='¡Enlace copiado!';setTimeout(()=>btn.textContent='Copiar enlace',1800)}catch{prompt('Copiá el enlace de esta página',location.href)}};
document.body.prepend(host);
})();