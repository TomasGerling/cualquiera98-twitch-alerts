@echo off
setlocal DisableDelayedExpansion
cd /d "%~dp0"
title C98 - Canjes 0.8.7
node.exe -e "const fs=require('node:fs');try{new Function('require',fs.readFileSync(process.argv[1],'utf8').split('::C98087::').pop())(require)}catch(e){console.error(e.message);process.exitCode=1}" "%~f0"
if errorlevel 1 goto fail
node.exe C98-Twitch-087.cjs --test
if errorlevel 1 goto fail
echo Panel de canjes http://127.0.0.1:3098/canjes
node.exe C98-Twitch-087.cjs --open
if errorlevel 1 goto fail
exit /b
:fail
pause
exit /b 1
::C98087::
const fs=require('node:fs'),path=require('node:path'),file='Taller-de-canjes-C98-V5.html',dest='C98-Twitch-087.cjs';
if(!fs.existsSync(file))throw Error('Coloca '+file+' junto al iniciador.');
const html=fs.readFileSync(file,'utf8');
for(const mark of ['function part5(','function back(){','requestAnimationFrame(tick)','El despertar ancestral','function client12('].slice(0,4))if(!html.includes(mark))throw Error('Taller V5 incorrecto. Falta '+mark);
const src=build(fs.readFileSync('C98-Twitch-084.cjs','utf8'));
new Function(src);
if(!fs.existsSync(dest))fs.writeFileSync(dest,src,{flag:'wx'});
else if(fs.readFileSync(dest,'utf8')!==src)throw Error('Ya existe una version distinta de '+dest+'. Guardala aparte antes de continuar.');
console.log('C98 0.8.7 - 25 canjes - base 0.8.4 conservada');
function engine12(){
const type='channel.channel_points_custom_reward_redemption.add',titles=['Una banana','Ronda de mate','El cofre misterioso','El rey ha muerto','Alteración del universo','Tomatazo','De pesca','Ataque de Vhalestra','La invasión pirata','Error 404 · Cualquiera98','Caricias','Poción sospechosa','Entrenamiento ninja','Duelo al amanecer','El fin de los tiempos','A dormir','Estrella de rock','Actividad paranormal','La furia de Vhalestra','Apocalipsis del reino','Hielito','Mal día','Lluvia de bananas','Aprendiz de hechicero','El despertar ancestral'],
cost=[100,300,1000,5000,10000,150,400,1250,3500,10000,100,450,1000,3000,12500,200,500,1250,4500,15000,150,400,1500,4000,15000],duration=[8,11,14,17,23,8,13,14,19,24,8,12,14,19,24,10,13,15,19,25,8,12,15,20,26],
prompts=['Una banana y un corazón','Compartí unos mates','Descubrí la bufanda carmesí','Vhalestra corona al monito','Abrí un portal cósmico','Un tomate directo a la cara','Pez, bota o diamante','Un estornudo de fuego','Combate naval en el reino','Una falla ficticia y un martillo','Dale mimos al mono','Tres efectos sorpresa','Clones entre el humo','Un combate con tres finales','El reino viaja por el tiempo','Una siesta bajo las estrellas','Solo de guitarra','Un fantasma busca asustarlo','El dragón ataca el reino','Meteoritos y un refugio','Un cubito helado','Una nube muy insistente','Una montaña de bananas','Viajá a uno de tres mundos','El guardián te elige'],
catalog=titles.map((n,i)=>({title:'Kualqui · '+n,cost:cost[i],prompt:prompts[i]+' · '+duration[i]+' s',background_color:['#71849C','#29875F','#2463BB','#7943BD','#C56A17'][i%5],is_enabled:false,should_redemptions_skip_request_queue:false,is_global_cooldown_enabled:true,global_cooldown_seconds:[30,60,120,300,600][i%5]}));
let map=new Map(),enabled=false,loading=false,note='Vinculá Twitch y sincronizá el catálogo',screens=new Map(),job=null,queue=[],seen=new Set(),live=false,expires=0,check=0,locked=false,linked='',pending=new Map(),syncAt=0;
const now=Date.now,scene=()=>target+':'+(obs.current?.id||''),page=require('node:fs').readFileSync(require('node:path').join(__dirname,'Taller-de-canjes-C98-V5.html'),'utf8');
const html=page.replaceAll('scene===0||scene===5?34:scene===1?42:62','(window.size86||(scene===0||scene===5?34:scene===1?42:62))').replace(/<\/head>/i,'</head>').replace('<main>', '<style>body,html,main,aside,article,figure{margin:0!important;padding:0!important;width:100%!important;max-width:none!important;height:100%!important;display:block!important;overflow:hidden!important;background:transparent!important;border:none!important;border-radius:0!important}main>*:not(aside),aside>*:not(article),article>*:not(figure),#preview{display:none!important}canvas{display:block;width:100vw!important;height:100vh!important}</style><main>').replace('function back(){','function back(){return;').replace('requestAnimationFrame(tick)','g.clearRect(0,0,1920,1080);window.loaded12=true').replace(/<\/script>\s*<\/html>\s*$/,()=>';('+client12.toString()+')()</script></html>');
if(!html.includes('window.loaded12=true')||!html.includes('function back(){return;')||!html.includes('function part5(')||!html.includes('function client12('))throw Error('Taller V5 incompatible');
function ready(){return account?.uid&&channels.includes(type)&&live&&now()<expires&&[0,1,2].includes(target)&&!bench.running&&screens.size===1}
async function helix(path,method='GET',body){
 const a=account;if(!a?.uid)throw Error('Conectá Cualquiera98');let data=await api('https://api.twitch.tv/helix/channel_points/custom_rewards'+path.replace('UID',encodeURIComponent(a.uid)),{method,headers:{Authorization:'Bearer '+a.access,'Client-Id':a.client,'Content-Type':'application/json'},body:body?JSON.stringify(body):undefined});if(account!==a)throw Error('Cambió la sesión');return data.data||[]
}
async function sync(create){
if(loading||job||queue.length)return;loading=true;enabled=false;
try{
const all=await helix('?broadcaster_id=UID'),mine=await helix('?broadcaster_id=UID&only_manageable_rewards=true');
let next=new Map()
for(let [i,spec] of catalog.entries()){
let row=all.find(x=>x.title.toLowerCase()===spec.title.toLowerCase());
if(row&&!mine.some(r=>r.id===row.id))throw Error('Conflicto de nombre en '+spec.title);
if(!row&&create)[row]=await helix('?broadcaster_id=UID','POST',spec);
if(row){if(row.should_redemptions_skip_request_queue)throw Error('Revisá la cola de '+spec.title);next.set(row.id,{i,on:row.is_enabled,paused:row.is_paused})}
}
map=next;linked=account.uid;note=map.size+' de 25 vinculadas. Probá en OBS antes de activar.'
}catch(e){note='Sincronización interrumpida. '+e.message+' · Revisá el permiso de puntos y reintentá.'}
finally{loading=false}
}
function settle(j,ok){if(!j.test)pending.set(j.rid,{j,ok});note=(j.test?'Prueba ':'Canje ')+titles[j.i]+(ok?' completado':' interrumpido')}
function add(e){
let r=map.get(e.reward?.id);if(!r||seen.has(e.id)||e.broadcaster_user_id!==account?.uid||e.status!=='unfulfilled')return;
seen.add(e.id);if(seen.size>3000)seen.delete(seen.values().next().value);
let j={rid:e.id,reward:e.reward.id,i:r.i,user:e.user_login,at:now(),scene:scene(),uid:account.uid};
if(!enabled||!ready()||queue.length>=8)return settle(j,false);queue.push(j)
}
function beat(b){
if(!/^[a-f0-9-]{36}$/.test(b.id))return {};
if(b.on)screens.set(b.id,now());else screens.delete(b.id);
if(!b.on||screens.size!==1)return {};
if(!job&&queue.length){
let j=queue.shift();if(j.scene!==scene()||now()-j.at>150000||(!j.test&&(!enabled||!ready()))){settle(j,false);return {}}
job={...j,token:require('crypto').randomUUID(),start:now(),client:b.id}
}
if(job?.client!==b.id)return {};
if(job.scene!==scene()||(!job.test&&!ready())){settle(job,false);job=null;return {}}
if(b.done===job.token){
let ok=b.frames>duration[job.i]*4&&now()-job.start>=duration[job.i]*1000-350&&!b.error;
if(ok&&!job.test&&job.i%5===4&&enabled)kualqui.reward12(job.i,job.user);
settle(job,ok);job=null;return {}
}
return {token:job.token,i:job.i,user:job.user}
}
async function tick12(){
for(let [id,t] of screens)if(now()-t>3200)screens.delete(id)
if(job&&(now()-job.start>(duration[job.i]+6)*1000||!screens.has(job.client)||job.scene!==scene())){settle(job,false);job=null}
while(queue.length&&now()-queue[0].at>150000)settle(queue.shift(),false);if(locked||loading||!account?.uid||process.argv.includes('--test'))return;
locked=true;
try{
if(linked!==account.uid&&channels.includes(type)&&now()>syncAt){syncAt=now()+60000;await sync(false)}
if(!map.size||linked!==account.uid)return;
if(now()>check){check=now()+20000;let a=account;let d=await api('https://api.twitch.tv/helix/streams?user_id='+a.uid,{headers:{Authorization:'Bearer '+a.access,'Client-Id':a.client}});live=!!d.data?.length;expires=now()+40000}
for(let [key,{j,ok}] of pending){
if(j.uid!==account.uid)continue;
try{await helix('/redemptions?broadcaster_id=UID&reward_id='+j.reward+'&id='+j.rid,'PATCH',{status:ok?'FULFILLED':'CANCELED'});pending.delete(key)}
catch(e){note='Revisá la cola de Twitch · '+e.message;if([400,404].includes(e.status))pending.delete(key)}
}
for(let [id,r] of map){if(loading)break;
let want=!!(enabled&&ready());if((want&&(!r.on||r.paused))||(!want&&r.on&&!r.paused)){
await helix('?broadcaster_id=UID&id='+id,'PATCH',want?{is_enabled:true,is_paused:false}:{is_paused:true});r.paused=!want;if(want)r.on=true
}}
}catch(e){note='Twitch · '+e.message;check=0}finally{locked=false}
}
if(!process.argv.includes('--test'))setInterval(tick12,1500).unref()
function client12(){
let j=null,frames=0,seen='',start=0,busy=false,last=0,visible=true,identity=crypto.randomUUID(),end=null;
window.addEventListener('obsSourceVisibleChanged',e=>visible=(e.detail?.visible??e.detail)!==false);
function clear(){g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,1920,1080)}
function draw(){
if(!j)return;
try{
 t=(performance.now()-start)/1000
 if(t>=items[id][4]||performance.now()-last>2900){end={done:j.token,frames,error:t<items[id][4]};j=null;clear();return}
 render();frames++;setTimeout(draw,40)
}catch{end={done:j.token,frames,error:true};j=null;clear()}
}
async function poll(){
if(busy||!window.loaded12)return;busy=true;
try{
let r=await fetch('/canjes12',{method:'POST',headers:{'Content-Type':'application/json','X-C98':'local'},body:JSON.stringify({op:'beat',id:identity,on:visible&&!document.hidden&&!!window.obsstudio&&innerWidth===1920&&innerHeight===1080,...end}),signal:AbortSignal.timeout(2100)}).then(r=>r.json())
last=performance.now();end=null
if(!r.token){j=null;clear()}
else if(r.token!==seen){
seen=r.token;$('#who').value=r.user;scene=r.s===1?0:r.s===2?2:1;places[scene]=r.xy;window.size86=r.size;select(r.i);play(false);frames=0;start=performance.now();j=r;draw()
}
}catch{}finally{busy=false}}
clear();setInterval(poll,550);poll()
}
const locFile=require('node:path').join(__dirname,'posiciones-canjes-085.json'),fs12=require('node:fs');let positions={}
try{positions=JSON.parse(fs12.readFileSync(locFile,'utf8'))}catch{}
function geometry86(item,s,big){
 const a=item.sceneItemTransform
 if(!a||!item.sceneItemEnabled||a.rotation||a.boundsType&&a.boundsType!=='OBS_BOUNDS_NONE')return
 const {sourceWidth:W,sourceHeight:H,cropLeft:L=0,cropRight:R=0,cropTop:T=0,cropBottom:B=0,scaleX:k=1,scaleY:h=1,positionX:X,positionY:Y,alignment:A=5}=a
 if(s===1&&(W!==1280||H!==960)||s===0&&(W!==1920||H!==1080))return
 const dx=X-(A&1?0:A&2?1:.5)*(W-L-R)*k,dy=Y-(A&4?0:A&8?1:.5)*(H-T-B)*h
 let list=s===1?[[462,299,136],[818,299,136],[462,899,136],[818,899,136]]:[big?[739,641,281.52]:[131,1048,142.8]]
 let points=list.filter(([x,y,z])=>x>=L&&x<W-R&&y-z*.5>=T&&y-z*.5<H-B).map(([x,y,z])=>[dx+(x-L)*k,dy+(y-T)*h,z*Math.abs(k)]).filter(([x,y,z])=>x>0&&x<1920&&y>0&&y<=1080&&z>0)
 if(points.length===1)return points[0].map(v=>Math.round(v)/4)
}
let items86=[],key86='',at86=0,ws86=null,pending86='',seq86=0,shop86=false,shopTime86=0
function probe86(){
 const ws=obs.ws
 if(!ws||ws.readyState!==1||!obs.current?.name||obs.changing||![0,1].includes(target))return
 if(ws86!==ws){
 ws86=ws
 ws.addEventListener('message',event=>{try{
 const {op,d}=JSON.parse(event.data)
 if(ws!==obs.ws||op!==7||d.requestId!==pending86||!d.requestStatus?.result||d.requestId!==('canjes86-'+seq86+'-'+scene()))return
 items86=d.responseData.sceneItems||[];key86=scene();at86=Date.now()
 }catch{}})
 }
 pending86='canjes86-'+(++seq86)+'-'+scene()
 try{ws.send(JSON.stringify({op:6,d:{requestType:'GetSceneItemList',requestId:pending86,requestData:{sceneName:obs.current.name}}}))}catch{}
}
if(!process.argv.includes('--test'))setInterval(probe86,750).unref()
function locate86(){
 const big=shop86&&Date.now()-shopTime86<3600
 if(target===0||target===1){
 if(scene()===key86&&Date.now()-at86<3000){
 let arr=items86.map(i=>({p:geometry86(i,target,big),i})).filter(v=>v.p)
 if(target===0)arr=arr.filter(v=>/petshop|trabaj|negocio|tienda/i.test(v.i.sourceName)&&v.i.inputKind==='browser_source')
 let best=arr.find(v=>/^marco$/i.test(v.i.sourceName))||arr.find(v=>v.i.inputKind==='browser_source')||arr[0]
 if(best)return [...best.p,'OBS · '+best.i.sourceName]
 }
 if(target===0&&big)return [184.75,160.25,70.38,'Petshop · atendiendo']
 }
 if(positions[scene()])return [...positions[scene()],target===1?34:target===0?35.7:62,'Manual']
 if(target===1){
 const name=obs.current?.name?.toLowerCase()||''
 if(/izq|der/.test(name))return [/izq/.test(name)?115.5:364.5,/abaj|infer/.test(name)?224.75:74.75,34,'Esquina estimada por nombre']
 }
 return [[32.75,262,35.7,'Petshop normal'],[342,74,34,'Sin lectura de Marco'],[382,228,62,'Inicio']][target]||[240,192,34,'Sin escena']
}
function xy(){return locate86().slice(0,2)}
function panel12(){
return '<!doctype html><meta charset=utf-8><title>Canjes · C98</title><style>body{margin:4% auto;max-width:920px;background:#121322;color:#eee;font:16px system-ui;padding:15px}button,a,input{background:#262940;color:#93f6d3;border:1px solid #444965;padding:11px;border-radius:7px;margin:4px;cursor:pointer}input{width:65px}#list{display:grid;grid-template-columns:repeat(auto-fit,minmax(205px,1fr))}#list button{text-align:left}p{line-height:1.6}pre{white-space:pre-wrap;color:#ffdf93}</style><a href="/">← Panel</a><h1>Kualqui · 25 canjes</h1><p>Fuente Navegador en OBS arriba de las demás, 1920 × 1080. Reutilizá la misma fuente en todas las escenas.</p><code>http://127.0.0.1:3098/canjes-obs</code><pre id="status12"></pre><button onclick="act(1)">Crear faltantes en Twitch</button><button onclick="act(2)">Activar en directo</button><button onclick="act(3)">Pausar</button><p>Posición de respaldo. La lectura de OBS tiene prioridad. X al centro e Y a los pies en píxeles de 1920 × 1080.</p>X<input id="xx" type=number> Y<input id="yy" type=number><button onclick="act(4)">Guardar posición</button><h2>Probar en OBS · sin puntos ni chat</h2><div id="list"></div><script>('+dashboard.toString()+')()</script>'
}
function dashboard(){
let sc=null
async function update(op=0,i){
let d=await fetch('/canjes12',{method:'POST',headers:{'Content-Type':'application/json','X-C98':'local'},body:JSON.stringify({op,i,x:Number(xx.value),y:Number(yy.value)})}).then(r=>r.json())
status12.textContent=d.status;if(sc!==d.scene){sc=d.scene;xx.value=d.xy[0]*4;yy.value=d.xy[1]*4}
if(!list.children.length)d.list.forEach((title,i)=>{let b=document.createElement('button');b.textContent=title;b.onclick=()=>update(5,i);list.append(b)})
}
window.act=update;update();setInterval(()=>update(),2000)
}
function action(b){
if(b.op==='beat'){let where=locate86();return {...beat(b),xy:where.slice(0,2),size:where[2],s:target}}
if(b.op==='anchor'){if(b.s===0&&typeof b.big==='boolean'&&b.visible){shop86=b.big;shopTime86=Date.now()}return {hide:!!job&&b.s===target}}
if(b.op===1&&!locked&&!loading){note='Sincronizando…';sync(true)}
if(b.op===2){enabled=map.size===25&&screens.size===1&&channels.includes(type)&&!loading;note=enabled?'Activación automática habilitada':'Revisá el permiso, la fuente y el catálogo'}
if(b.op===3){enabled=false;note='Pausando canjes'}
if(b.op===4&&b.x>=100&&b.x<=1820&&b.y>=260&&b.y<=1080){positions[scene()]=[b.x/4,b.y/4];fs12.writeFileSync(locFile,JSON.stringify(positions));note='Posición guardada'}
if(b.op===5&&Number.isInteger(b.i)&&catalog[b.i]){
if(!job&&!queue.length&&screens.size===1&&target>=0&&target<3){queue.push({i:b.i,user:'Cualquiera98',test:true,at:now(),scene:scene()});note='Ensayo en OBS'}else note='Revisá la escena, la fuente o esperá a que termine el canje'
}
return {status:[locate86()[3]+' · X '+Math.round(xy()[0]*4)+' Y '+Math.round(xy()[1]*4),obs.current?.name||'Manual','Fuentes OBS '+screens.size,channels.includes(type)?'Twitch conectado':'Reconectá Cualquiera98 con permiso de canjes',map.size+'/25 vinculados',enabled?'Automático':'En pausa',live&&now()<expires?'En directo':'Fuera de directo o verificando','Activos '+[...map.values()].filter(x=>x.on&&!x.paused).length,'Cola '+queue.length,'Confirmaciones pendientes '+pending.size,note].join(' · '),scene:scene(),xy:xy(),list:catalog.map(c=>c.title.slice(10)+' · '+c.cost)}
}
function handle(req,res,send){
if(req.method==='GET'&&req.url==='/canjes-obs')return send(200,html,'text/html')
if(req.method==='GET'&&req.url==='/canjes')return send(200,panel12(),'text/html')
if(req.method!=='POST'||req.headers.origin!==base||req.headers['x-c98']!=='local')return send(403,{})
let s='';req.on('data',d=>{if(s.length<2048)s+=d});req.on('end',()=>{try{send(200,action(JSON.parse(s)))}catch{send(400,{})}})
}
return {handle,type,add}
}
function build(s){s=s.replaceAll('\r\n','\n');
function change(a,b){if(!s.includes(a))throw Error('Falta en la base: '+a);s=s.replace(a,()=>b)}
change("const scopes='user:read:chat moderator:read:followers channel:read:subscriptions bits:read';","const scopes='user:read:chat moderator:read:followers channel:read:subscriptions bits:read channel:manage:redemptions';")
change('rules(a.uid).map','rules(a.uid).concat([[canjes12.type,"1",{broadcaster_user_id:a.uid}]]).map')
s=s.replace(/channels.length([!=]==)13/g,'channels.length$114')
change('const kind=p.subscription.type,event=p.event;', 'const kind=p.subscription.type,event=p.event;if(kind===canjes12.type){canjes12.add(event);return}')
change('return {start:startBot,state,','return {reward12(i,u){let c=channelSession(),a=account;if(!c?.uid||!a?.uid||mode!=="live"||bench.running||target<0||target>2||Date.now()<mutedUntil)return;let m={4:"Volví, @. En el otro universo ya habíamos terminado el juego.",9:"Problema solucionado. No vuelvas a tocar nada, @ 🔨",14:"Volví en el tiempo, @. Y sí, volvimos a cometer el mismo error.",19:"Sobrevivimos al fin del mundo, @. ¿Alguien vio dónde dejé el mate?",24:"El guardián te eligió, @. Yo le pedí que eligiera a alguien que sepa cebar mate."}[i];if(m)publish(c,a,m.replace("@","@"+u),[]).catch(()=>{})},start:startBot,state,')
change('function route(req,res){',engine12.toString()+'\nconst canjes12=engine12();\nfunction route(req,res){')
change("if(req.method==='GET'){","if(['/canjes','/canjes12','/canjes-obs'].includes(p))return canjes12.handle(req,res,send);if(req.method==='GET'){")
change('return page\n}',"return page.replace(/<body[^>]*>/i,m=>m+'<a href=/canjes style=\"display:block;padding:12px;color:#86eaca\">Canjes de Kualqui · 25 recompensas</a>')\n}")
change('window.visit11=(c,sheet,a)=>{',`let hide12=0;setInterval(async()=>{try{let b=await fetch('/canjes12',{method:'POST',headers:{'X-C98':'local','Content-Type':'application/json'},body:JSON.stringify({op:'anchor',s,big:window.staff86,visible:!document.hidden}),signal:AbortSignal.timeout(1200)}).then(r=>r.json());hide12=b.hide?Date.now()+1600:0}catch{}},220);window.visit11=(c,sheet,a)=>{if(Date.now()<hide12)return true;`)
change('function script(i){','function script(i){const raw=scriptOriginal87(i);return i===0?raw.replace("function staff(big,party,dt){","function staff(big,party,dt){window.staff86=big;"):raw}function scriptOriginal87(i){')
if(s.includes("const server=http.createServer(route);")&&s.includes("async function selfTest()"))s=s.replace("async function selfTest(){", "async function selfTest(){const check87=panel();script(0);script(1);script(0);if(check87!==panel())throw Error('Cambio inesperado del panel al cargar Petshop');")
return s.replaceAll('0.8.4','0.8.7')
}
