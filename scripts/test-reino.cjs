// Ejecutar desde la raíz con Node 18 o posterior.
const fs=require('node:fs');
function test(js){
const handlers={},clock={t:0},sounds=[],seen=[],nodes=[];
let callback;
const canvas={style:{},getContext:()=>({createImageData:(w,h)=>({data:new Uint8ClampedArray(w*h*4)}),putImageData(im){if(!im.data.some(x=>x))throw Error('Lienzo vacío')},clearRect(){}})};
const mock={style:{},replaceChildren(){}};
class Audio{play(){sounds.push(this.src.length);return Promise.resolve()}pause(){}}
class AudioContext{
 createGain(){return {connect(){},gain:{setValueAtTime(){},linearRampToValueAtTime(){},exponentialRampToValueAtTime(){}}}}
 createOscillator(){return {frequency:{setValueAtTime(){},exponentialRampToValueAtTime(){}},connect(){},start(){nodes.push(1)},stop(){}}}
 createBiquadFilter(){return {frequency:{},Q:{},connect(){}}}
}
const code=js.replace('current=queue.shift();','current=queue.shift();seen.push(current);');
new Function('window','document','Audio','AudioContext','performance','requestAnimationFrame','cancelAnimationFrame','atob','seen',code)(
 {addEventListener:(n,f)=>handlers[n]=f},{createElement:()=>canvas,getElementById:()=>mock},Audio,AudioContext,{now:()=>clock.t},fn=>{callback=fn;return 1},()=>{callback=null},atob,seen);
handlers.onWidgetLoad({detail:{fieldData:{seconds:6}}});
const emit=(listener,event)=>handlers.onEventReceived({detail:{listener,event}});
emit('message',{name:'chat'});
emit('follower-latest',{name:'A'.repeat(25)});
emit('subscriber-latest',{name:'abc',amount:1});
emit('subscriber-latest',{name:'abc',amount:10});
emit('subscriber-latest',{sender:'Alex',bulkGifted:true,amount:5});
emit('subscriber-latest',{gifted:true,isCommunityGift:true});
emit('cheer-latest',{name:'Luna',amount:500});
emit('raid-latest',{name:'Nico',amount:24});
emit('subscriber-latest',{sender:'Sam',gifted:true,amount:6});
for(let i=0;i<500&&callback;i++){clock.t+=100;callback(clock.t)}
if(seen.map(e=>e.idx).join('')!=='0123453'||seen[3].name!=='Alex'||seen[6].lines[1]!=='@ regaló 1 sub.'||seen[4].lines[1]!=='¡Forjé 500 bits!'||sounds.length!==7||!nodes.length||callback)throw Error('Eventos o audio incorrectos');
emit('widget-button',{field:'demo_raid'});emit('event:skip');
if(seen[7].idx!==5||callback)throw Error('Error de prueba o salto');
return [sounds.length,nodes.length]
}
console.log('Pruebas de eventos superadas. MP3 y osciladores simulados',test(fs.readFileSync('streamelements/widget.js','utf8')));
