const fs=require('node:fs'),P=require('node:path'),A=require('node:assert/strict');
const data=P.join(__dirname,'../data/tensile'),out=P.join(__dirname,'../docs'),html=fs.readFileSync(process.argv[2]||P.join(out,'index.html'),'utf8');
let set={},q=[];
function elm(){return {dataset:{},classList:{toggle(){}},setAttribute(){},children:[],appendChild(v){this.children.push(v)},set innerHTML(v){this.contents=v;this.children=[]},get innerHTML(){return this.contents||''}}}
for (const m of html.matchAll(/id="(\w+)"/g)) set[m[1]]=elm();
const document={documentElement:{},getElementById:id=>set[id],createElement:elm};
const script=html.match(/<script>([\s\S]*)<\/script>/)[1];
globalThis.location={search:process.argv[3]||'?lang=es'};
const z=new Function('document','requestAnimationFrame',script+';return {get,go,play,markers,draw,exportCSV,current:()=>[day,run]}')(document,c=>q.push(c));
const rows=fs.readFileSync(P.join(data,'daily.csv'),'utf8').trim().split('\n').slice(1).map(a=>a.split(','));
A.equal(document.documentElement.lang,globalThis.location.search.includes('lang=es')?'es':'en');A.equal(set.series.value,'A300');set.speed.value='4×';
let tests=0;
for (let lang=0;lang<2;lang++){
 A.ok(document.title.includes(document.documentElement.lang==='en'?'Tungsten':'tungsteno'));
 for(let s of ['A300','A500','B300','C90']){
    set.series.onchange({target:{value:s}});A.equal(z.current()[0],0);
    for (let [k,t,fluence,id,left,right,peak,te,end,w] of rows){
     if(k!==s)continue;
     set.time.oninput({target:{value:t}});let a=z.get(+t);
     A.ok(Math.abs(+peak-Math.max(...a.y))<1e-5);
     A.ok(Math.abs(+te-a.TE_pct)<1e-7);A.ok(Math.abs(+end-a.x.at(-1))<1e-6);
     A.equal(id,a.id||'interpolation');
     A.ok(!/NaN|undefined|Infinity/.test(set.main.innerHTML+set.zoom.innerHTML));
     A.ok(set.main.innerHTML.includes('stroke-dasharray')===!a.id);
     A.ok(z.exportCSV().includes(a.id||'graphical_interpolation'));
     tests++
    }
    for(let s of set.samples.children){s.onclick();A.equal(z.current()[0],+s.dataset.t)}
    set.rewind.onclick();z.play();let ticks=0,last=0,seen=new Set;
    while(q.length){A.ok(++ticks<500);q.shift()(ticks*100);let d=z.current()[0];A.ok(d>=last);last=d;seen.add(d)}
    for(let t of z.markers())A.ok(seen.has(t));
    A.equal(z.current()[1],false);A.equal(last,+set.time.max)
 }
 set.lang.onclick();
}
console.log('PASS',tests,'daily and exact-test positions, 8 complete playbacks, two languages, SVG and CSV.');
