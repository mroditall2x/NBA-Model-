// De Game court: every pick is a shot. Ungraded = hanging in the air. Win = drops in. Loss = rims out.
const court={ready:false,items:[],sel:0};
function startCourt(rows,res){
  const $=s=>document.querySelector(s), last=n=>String(n).replace(/ (Jr\.?|Sr\.?|II|III|IV)$/,'').split(' ').slice(1).join(' ')||n;
  const g=rows.map(r=>(res[r.player+r.stat]||{}).result||''), w=g.filter(x=>x==='Win').length, l=g.filter(x=>x==='Loss').length, n=rows.length, open=n-g.filter(Boolean).length;
  const h=$('#ht'); h.textContent=!n?'The floor is empty':open?`${open} shot${open>1?'s':''} in the air`:`${w} made, ${l} missed`;
  const sm=document.createElement('small'); sm.textContent=!n?'The card lands around 4:50 PM CT.':'The farther out the shot, the lower the model\'s chance. Tap a ball.'; h.append(sm);
  $('#lower').hidden=!n;
  const pick=(i,shoot)=>{ if(!n) return; court.sel=(i+n)%n; const r=rows[court.sel], t=$('#lt'); t.textContent='';
    const b=document.createElement('b'), s=document.createElement('span'); b.textContent=`${r.player}, ${r.side==='More'?'Over':'Under'} ${r.line}`;
    const x=res[r.player+r.stat]; s.textContent=`${STAT[r.stat]||r.stat}. ${x?`${x.result==='Win'?'Made it':x.result==='Loss'?'Missed':x.result}, finished with ${x.actual}`:`Model ${pct(chance(r))}, price needs ${pct(needs(r))}`}`;
    t.append(b,s); document.querySelectorAll('.pc.sel').forEach(e=>e.classList.remove('sel')); const c=document.getElementById('p'+court.sel); if(c)c.classList.add('sel');
    if(shoot&&court.items[court.sel]) court.items[court.sel].t0=performance.now(); };
  $('#prev').onclick=()=>pick(court.sel-1,true); $('#next').onclick=()=>pick(court.sel+1,true);
  const labs=$('#labs'); labs.textContent='';
  rows.forEach((r,i)=>{const b=document.createElement('button');b.className='lab';b.textContent=last(r.player);b.onclick=()=>pick(i,true);labs.append(b)});
  try{ court.ready||build(); layout(rows,g); }catch(e){ console.warn('court off',e); labs.textContent=''; }
  court.pick=pick; pick(0);
}
function build(){
  const T=THREE, host=document.querySelector('#hero'), rnd=(s=>()=>(s=s*16807%2147483647)/2147483647)(77);
  const R=court.R=new T.WebGLRenderer({antialias:true,powerPreference:'low-power'}); R.setPixelRatio(Math.min(devicePixelRatio||1,2)); R.outputEncoding=T.sRGBEncoding; R.shadowMap.enabled=true; host.prepend(R.domElement);
  const S=court.S=new T.Scene(); S.background=new T.Color('#061a0c'); S.fog=new T.Fog('#061a0c',60,130);
  const C=court.C=new T.PerspectiveCamera(48,1,.1,300);
  // floor, drawn to scale: 16 px a foot, hoop centre at the origin
  const k=16,c=document.createElement('canvas'); c.width=70*k;c.height=64*k; const x=c.getContext('2d'); x.fillStyle='#0f4a26';x.fillRect(0,0,c.width,c.height); x.translate(35*k,11.25*k);x.scale(k,k);
  for(let i=-25;i<25;i+=.5)for(let z=-5.25-rnd()*6;z<41.75;){const L=5+rnd()*7,a=Math.max(z,-5.25),b=Math.min(z+L,41.75);x.fillStyle=`hsl(${31+rnd()*5},${54+rnd()*9}%,${60+rnd()*9}%)`;if(b>a)x.fillRect(i,a,.49,b-a-.03);z+=L}
  x.fillStyle='#17653a';x.fillRect(-8,-5.25,16,19);x.beginPath();x.arc(0,13.75,6,0,7);x.fill();
  x.fillStyle='#60cffa';x.beginPath();x.arc(0,41.75,6,Math.PI,0);x.fill();
  x.strokeStyle='#fff';x.lineWidth=.26;x.strokeRect(-25,-5.25,50,47);x.strokeRect(-8,-5.25,16,19);x.beginPath();x.arc(0,13.75,6,0,Math.PI);x.stroke();
  const a3=Math.acos(22/23.75);x.beginPath();x.moveTo(22,-5.25);x.lineTo(22,23.75*Math.sin(a3));x.arc(0,0,23.75,a3,Math.PI-a3);x.lineTo(-22,-5.25);x.stroke();x.beginPath();x.arc(0,0,4,0,Math.PI);x.stroke();
  x.fillStyle='#0f4a26';x.font='900 7px "Big Shoulders Display",Impact,sans-serif';x.textAlign='center';x.fillText('DE GAME',0,34.3);
  const ft=new T.CanvasTexture(c);ft.encoding=T.sRGBEncoding;ft.anisotropy=8;
  const fl=new T.Mesh(new T.PlaneGeometry(70,64),new T.MeshStandardMaterial({map:ft,roughness:.42,metalness:.05}));fl.rotation.x=-Math.PI/2;fl.position.z=20.75;fl.receiveShadow=true;S.add(fl);
  S.add(new T.HemisphereLight('#dff3ff','#2c5a38',.62));
  const sp=new T.SpotLight('#fff3dc',1.15,120,.62,.6,1);sp.position.set(10,48,26);sp.target.position.set(0,0,12);sp.castShadow=true;sp.shadow.mapSize.set(1024,1024);S.add(sp,sp.target);
  // stands: rows of people and phone lights behind the basket
  const pp=[],pc=[],q=new T.Color();for(let r=0;r<17;r++)for(let i=0;i<120;i++){const a=(-.5+i/119)*2.7,d=38+r*2.5;pp.push(Math.sin(a)*d+rnd(),1.5+r*2+rnd()*.7,12-Math.cos(a)*d);const b=rnd();q.set(b>.985?'#ffffff':b>.7?'#2f7d4b':b>.4?'#1c5733':'#3d6f86').multiplyScalar(b>.985?1:.75-r*.026);pc.push(q.r,q.g,q.b)}
  const dot=document.createElement('canvas');dot.width=dot.height=32;const dx=dot.getContext('2d');dx.fillStyle='#fff';dx.beginPath();dx.arc(16,10,7,0,7);dx.fill();dx.beginPath();dx.ellipse(16,30,14,13,0,0,7);dx.fill();
  const pg=new T.BufferGeometry();pg.setAttribute('position',new T.Float32BufferAttribute(pp,3));pg.setAttribute('color',new T.Float32BufferAttribute(pc,3));S.add(new T.Points(pg,new T.PointsMaterial({size:2.1,map:new T.CanvasTexture(dot),alphaTest:.5,vertexColors:true,fog:false})));
  // basket
  const st=new T.MeshStandardMaterial({color:'#123f22',roughness:.6}),box=(w,h,d,X,Y,Z,m)=>{const o=new T.Mesh(new T.BoxGeometry(w,h,d),m);o.position.set(X,Y,Z);o.castShadow=true;S.add(o);return o};
  box(1.3,9.5,1.3,0,4.7,-9.6,st);const arm=box(.7,.7,6.8,0,10.6,-6.4,st);arm.rotation.x=-.2;
  const bb=document.createElement('canvas');bb.width=576;bb.height=336;const y=bb.getContext('2d');y.fillStyle='#e8f6fb';y.fillRect(0,0,576,336);y.fillStyle='#c8e6f0';y.beginPath();y.moveTo(0,0);y.lineTo(260,0);y.lineTo(90,336);y.lineTo(0,336);y.fill();y.strokeStyle='#17653a';y.lineWidth=18;y.strokeRect(9,9,558,318);y.lineWidth=10;y.strokeRect(192,140,192,142);
  const bt=new T.CanvasTexture(bb);bt.encoding=T.sRGBEncoding;const bo=box(6,3.5,.16,0,11.25,-1.35,new T.MeshStandardMaterial({map:bt,roughness:.25,transparent:true,opacity:.93}));
  const rim=new T.Mesh(new T.TorusGeometry(.78,.07,10,36),new T.MeshStandardMaterial({color:'#f0571e',roughness:.4}));rim.rotation.x=Math.PI/2;rim.position.y=10;S.add(rim);
  const nv=[];for(let i=0;i<12;i++)for(let j=0;j<4;j++)for(const s of[1,-1]){const rr=v=>.76-.3*Math.sqrt(v/4),a=(i+j*.5)*Math.PI/6,b=a+s*Math.PI/12;nv.push(Math.cos(a)*rr(j),10-j*.42,Math.sin(a)*rr(j),Math.cos(b)*rr(j+1),10-(j+1)*.42,Math.sin(b)*rr(j+1))}
  const ng=new T.BufferGeometry();ng.setAttribute('position',new T.Float32BufferAttribute(nv,3));court.net=new T.LineSegments(ng,new T.LineBasicMaterial({color:'#fff'}));S.add(court.net);
  // ball skin
  const bc=document.createElement('canvas');bc.width=512;bc.height=256;const z=bc.getContext('2d');z.fillStyle='#d9691f';z.fillRect(0,0,512,256);for(let i=0;i<5200;i++){z.fillStyle=rnd()>.5?'#c45a16':'#e87f35';z.fillRect(rnd()*512,rnd()*256,2,2)}z.strokeStyle='#2a1408';z.lineWidth=7;z.beginPath();z.moveTo(0,128);z.lineTo(512,128);for(const u of[0,256,512]){z.moveTo(u,0);z.lineTo(u,256)}z.stroke();for(const u of[128,384]){z.beginPath();z.ellipse(u,128,62,96,0,0,7);z.stroke()}
  court.skin=new T.CanvasTexture(bc);court.skin.encoding=T.sRGBEncoding;court.group=new T.Group();S.add(court.group);
  const size=()=>{const W=host.clientWidth,H=host.clientHeight;if(!W||!H)return;R.setSize(W,H,false);C.aspect=W/H;C.fov=W/H<1?62:W/H<1.6?46:36;C.updateProjectionMatrix();court.W=W;court.H=H;court.dirty=true};
  new ResizeObserver(size).observe(host);size();
  court.yaw=0;let d=null;const el=R.domElement;
  el.addEventListener('pointerdown',e=>d={x:e.clientX,y:e.clientY,w:court.yaw});el.addEventListener('pointermove',e=>{if(d)court.yaw=Math.max(-.7,Math.min(.7,d.w-(e.clientX-d.x)*.004))});
  el.addEventListener('pointerup',e=>{if(d&&Math.hypot(e.clientX-d.x,e.clientY-d.y)<8){const b=el.getBoundingClientRect(),m=[e.clientX-b.left,e.clientY-b.top];let best=null,bd=60;court.items.forEach((o,i)=>{const q=Math.hypot(o.sx-m[0],o.sy-m[1]);if(q<bd){bd=q;best=i}});if(best!=null)court.pick(best,true)}d=null});el.addEventListener('pointercancel',()=>d=null);
  court.still=matchMedia('(prefers-reduced-motion:reduce)').matches;court.t0=performance.now();court.ready=true;
  document.fonts&&document.fonts.load('900 40px "Big Shoulders Display"').then(()=>{x.fillStyle='#d9a566';x.fillRect(-14,27.6,28,7.4);x.fillStyle='#0f4a26';x.font='900 7px "Big Shoulders Display",Impact,sans-serif';x.fillText('DE GAME',0,34.3);ft.needsUpdate=true}).catch(()=>{});
  (function loop(now){requestAnimationFrame(loop);if(document.hidden||document.querySelector('#hero').hidden||scrollY>court.H+80)return;frame(now||performance.now())})();
}
function layout(rows,g){
  const T=THREE,n=rows.length,now=performance.now();court.group.clear();
  court.items=rows.map((r,i)=>{const m=Math.max(.48,Math.min(.72,chance(r))),d=9+(.72-m)/.24*17,a=n>1?(-1.12+2.24*i/(n-1)):.5,from=new T.Vector3(Math.sin(a)*d,0.4,Math.cos(a)*d*.95+1);
    const win=g[i]==='Win',loss=g[i]==='Loss',end=new T.Vector3(loss?Math.sin(a)*.75:0,10.25,loss?.6:0),top=12.6+d*.13;
    const at=t=>new T.Vector3().lerpVectors(from,end,t).setY((1-t)*(1-t)*from.y+2*t*(1-t)*(2*top-(from.y+end.y)/2)+t*t*end.y);
    const ball=new T.Mesh(new T.SphereGeometry(.92,28,20),new T.MeshStandardMaterial({map:court.skin,roughness:.62}));ball.castShadow=true;
    const col=win?'#60cffa':loss?'#e8705f':'#ffffff',N=40,all=[...Array(N+1)].map((_,j)=>at(j/N));
    const tube=new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3(all),48,.09,6),new T.MeshBasicMaterial({color:col,transparent:true,opacity:.85}));
    const ring=new T.Mesh(new T.RingGeometry(.9,1.25,32),new T.MeshBasicMaterial({color:'#0f4a26'}));ring.rotation.x=-Math.PI/2;ring.position.set(from.x,.04,from.z);
    court.group.add(ball,tube,ring);return{ball,tube,at,end,from,win,loss,a,t0:now+(court.still?-1e5:900+i*170),i}});
}
function frame(now){
  const T=THREE,C=court.C,e=court.still?1:1-Math.pow(1-Math.min(1,(now-court.t0)/1900),3),tall=court.W/court.H<1,sway=court.still?0:Math.sin(now/5200)*.05,yaw=court.yaw+sway+(1-e)*.9,D=(tall?39:41)-(1-e)*14;
  C.position.set(Math.sin(yaw)*D,(tall?18:12)+(1-e)*16,Math.cos(yaw)*D+4);C.lookAt(0,tall?8.6:8.4,5);
  let hit=0;const labs=document.querySelectorAll('.lab'),used=[];
  for(const o of court.items){let s=(now-o.t0)/1000;const b=o.ball,done=o.win||o.loss,F=1.25;if(s<0)s=0;let t;
    if(!done){t=.52*(1-Math.pow(1-Math.min(1,s/F),2.2));b.position.copy(o.at(t));if(!court.still)b.position.y+=Math.sin(now/700+o.i*1.7)*.22*(t/.52)}
    else if(s<F){t=s/F;b.position.copy(o.at(t))}
    else{t=1;const f=s-F;if(o.win){const y=10.25-16*f*f;if(f<.35)hit=Math.max(hit,1-f/.35);b.position.set(0,Math.max(y,.92),0);if(y<=.92){const z=Math.min(1,(f-.76)/1.1);b.position.set(Math.sin(o.a)*5.5*z,.92+Math.abs(Math.sin(z*7))*2.2*(1-z),(3+Math.cos(o.a)*3)*z)}}
      else{const z=Math.min(1,f/1.4),y=10.25+9*f-16*f*f;b.position.set(Math.sin(o.a)*(.75+11*z),y>.92?y:.92+Math.abs(Math.sin(z*9))*(1-z)*2,.6+(4+Math.cos(o.a)*8)*z)}}
    if(!court.still&&(s<4||!done)){b.rotation.x-=done?.09:.018;b.rotation.y+=.004}
    o.tube.geometry.setDrawRange(0,Math.floor(48*t)*36);o.tube.material.opacity=o.i===court.sel?1:.5;b.scale.setScalar(o.i===court.sel?1.25:1);
    const v=(done&&s>=F?o.at(.5):b.position.clone()).project(C),q=b.position.clone().project(C);o.sx=(q.x+1)/2*court.W;o.sy=(1-q.y)/2*court.H;
    const L=labs[o.i];if(L){const w=L.offsetWidth,lx=Math.max(4,Math.min(court.W-w-4,(v.x+1)/2*court.W-w/2));L.style.visibility=o.i===court.sel||(!done&&court.items.length<7)?'visible':'hidden';let ly=(1-v.y)/2*court.H+(done?-34:20);for(let k=0;k<9&&L.style.visibility==='visible'&&used.some(u=>Math.abs(u[1]-ly)<26&&lx<u[0]+u[2]+4&&u[0]<lx+w+4);k++)ly+=27;if(L.style.visibility==='visible')used.push([lx,ly,w]);L.style.transform=`translate(${lx}px,${Math.max(100,ly)}px)`;L.classList.toggle('on',o.i===court.sel)}}
  court.net.scale.set(1-hit*.12,1+hit*.28,1-hit*.12);court.net.position.y=-10*hit*.28;
  court.R.render(court.S,C);
}
