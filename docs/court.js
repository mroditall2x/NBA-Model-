// De Game court: every pick is a shot. Ungraded = hanging in the air. Win = drops in. Loss = rims out.
const court={ready:false,items:[],sel:0};
// Scene units are feet. Keep the basketball smaller than the 18-inch rim.
const BALL_R=.395, RIM_Y=10, RIM_R=.78, RIM_TUBE=.07, GRAVITY=32.174;
// Drawn larger than true size so a phone can see and tap it. It still fits through the rim.
const BALL_SHOW=1.6;
const FLIGHT_SPIN=11.5, FLOOR_BOUNCE=.52;
const clamp=(x,min,max)=>Math.max(min,Math.min(max,x));
function startCourt(card,res,extras=[],led=[],calls={}){
  const $=s=>document.querySelector(s), last=n=>String(n).replace(/ (Jr\.?|Sr\.?|II|III|IV)$/,'').split(' ').slice(1).join(' ')||n;
  const rows=[...card,...extras], n=rows.length, c=card.length;
  const skip=rows.map(r=>!r.kind&&calls[r.player+r.stat]?.call==='SKIP'), reviewed=card.some(r=>calls[r.player+r.stat]);
  const g=rows.map(r=>r.kind?r.result:(res[r.player+r.stat]||{}).result||''), cg=g.slice(0,c).filter((_,i)=>!skip[i]), sk=skip.filter(Boolean).length, w=cg.filter(x=>x==='Win').length, l=cg.filter(x=>x==='Loss').length, open=g.filter(x=>!x).length;
  const head=!n?'The card lands around 4:50 PM CT':cg.some(x=>!x)||!c?`${open} shots in the air`:`${w} made, ${l} missed${sk?`, ${sk} skipped`:' on the card'}`;
  $('#ht').textContent=head; $('#lower').hidden=!n;
  const call=r=>r.kind?r.call:`${r.side==='More'?'Over':'Under'} ${r.line} ${STAT[r.stat]||r.stat}`;
  const pick=(i,shoot)=>{ if(!n) return; court.sel=(i+n)%n; const r=rows[court.sel], x=r.kind?(r.result?r:null):res[r.player+r.stat], t=$('#lt'); t.textContent='';
    const b=document.createElement('b'), s=document.createElement('span'), did=x&&(x.result==='Win'?'Made it':x.result==='Loss'?'Missed':'Did not play');
    b.textContent=r.kind?`${r.player}, ${r.call}`:`${r.player}, ${r.side==='More'?'Over':'Under'} ${r.line}`;
    s.textContent=r.kind?`${r.kind==='boom'?'30-point ball':'Long shot'}. ${x?did+(x.actual?`, ${x.actual}`:''):`Model ${pct(r.model)}`}`:`${STAT[r.stat]||r.stat}. ${x?`${did}${x.result==='Win'||x.result==='Loss'?`, finished with ${x.actual}`:''}`:`Model ${pct(chance(r))}, price needs ${pct(needs(r))}`}`;
    if(skip[court.sel]) s.textContent='Skipped in review. '+s.textContent;
    t.append(b,s); document.querySelectorAll('.pc.sel').forEach(e=>e.classList.remove('sel')); const el=document.getElementById('p'+court.sel); if(el)el.classList.add('sel');
    if(shoot&&court.items[court.sel]) court.items[court.sel].t0=performance.now()-(court.still?1e5:0); };
  $('#prev').onclick=()=>pick(court.sel-1,true); $('#next').onclick=()=>pick(court.sel+1,true);
  const labs=$('#labs'); labs.textContent='';
  rows.forEach((r,i)=>{const b=document.createElement('button');b.className='lab';b.textContent=(r.kind==='boom'?'30+ ':r.kind==='long'?'Long shot: ':'')+last(r.player)+(skip[i]?', skipped':'');b.onclick=()=>pick(i,true);labs.append(b)});
  // Top play = the first card pick (card order), skipping any the review SKIPped. Deon 12/23.
  const live=card.filter((_,i)=>!skip[i]), top=live.length?live[0]:null, pending=!!c&&!reviewed&&cg.some(x=>!x), boom=extras.find(x=>x.kind==='boom');
  const rec=rs=>{const W=rs.filter(r=>r.result==='Win').length,L=rs.filter(r=>r.result==='Loss').length,u=rs.reduce((a,r)=>a+(+r.units||0),0);return[`${W}-${L}`,`${u<0?'−':'+'}${Math.abs(u).toFixed(1)}u`]};
  const A=rec(led), B=rec(led.filter(r=>r.date>=RULE));
  const slot=(title,r,x,line)=>r?{title,name:last(r.player),line,big:pct(r.kind?r.model:chance(r)),res:x&&x.result||''}:{title,name:'None yet',line:'',big:'',res:''};
  court.board={rec:led.length?[A[0]+' this season',A[1],B[0]+' since Dec 17',B[1],head]:[head],
    a:slot(pending?'Top play, pending review':'Top play',top,top&&res[top.player+top.stat],top?call(top):''),b:slot('30-point watch',boom,boom,'30+ points'),ai:top?rows.indexOf(top):-1,bi:boom?rows.indexOf(boom):-1,off:NO_NBA!==null&&NO_NBA===day};
  if(court.board.off) $('#ht').textContent='There is no NBA today, enjoy your day :)';
  try{ court.ready||build(); court.jumbo.draw(); layout(rows,g,skip); }catch(e){ console.warn('court off',e); labs.textContent=''; }
  court.pick=pick; pick(0);
}
function build(){
  const T=THREE, host=document.querySelector('#hero'), rnd=(s=>()=>(s=s*16807%2147483647)/2147483647)(77);
  const R=court.R=new T.WebGLRenderer({antialias:true,powerPreference:'low-power'}); R.setPixelRatio(Math.min(devicePixelRatio||1,2)); R.outputEncoding=T.sRGBEncoding; R.shadowMap.enabled=true; host.prepend(R.domElement);
  const S=court.S=new T.Scene(); S.background=new T.Color('#080b10'); S.fog=new T.Fog('#080b10',60,130);
  const C=court.C=new T.PerspectiveCamera(48,1,.1,300);
  // floor, drawn to scale: 16 px a foot, hoop centre at the origin
  const k=16,c=document.createElement('canvas'); c.width=70*k;c.height=64*k; const x=c.getContext('2d'); x.fillStyle='#0b141d';x.fillRect(0,0,c.width,c.height); x.translate(35*k,11.25*k);x.scale(k,k);
  for(let i=-25;i<25;i+=.5)for(let z=-5.25-rnd()*6;z<41.75;){const L=5+rnd()*7,a=Math.max(z,-5.25),b=Math.min(z+L,41.75);x.fillStyle=`hsl(${210+rnd()*6},${13+rnd()*5}%,${33+rnd()*6}%)`;if(b>a)x.fillRect(i,a,.49,b-a-.03);z+=L}
  x.fillStyle='#12304a';x.fillRect(-8,-5.25,16,19);x.beginPath();x.arc(0,13.75,6,0,7);x.fill();
  x.fillStyle='#bfe6ff';x.beginPath();x.arc(0,41.75,6,Math.PI,0);x.fill();
  x.strokeStyle='#eaf6ff';x.lineWidth=.26;x.strokeRect(-25,-5.25,50,47);x.strokeRect(-8,-5.25,16,19);x.beginPath();x.arc(0,13.75,6,0,Math.PI);x.stroke();
  const a3=Math.acos(22/23.75);x.beginPath();x.moveTo(22,-5.25);x.lineTo(22,23.75*Math.sin(a3));x.arc(0,0,23.75,a3,Math.PI-a3);x.lineTo(-22,-5.25);x.stroke();x.beginPath();x.arc(0,0,4,0,Math.PI);x.stroke();
  x.fillStyle='#bfe6ff';x.font='900 7px "Big Shoulders Display",Impact,sans-serif';x.textAlign='center';x.fillText('DE GAME',0,34.3);
  const ft=new T.CanvasTexture(c);ft.encoding=T.sRGBEncoding;ft.anisotropy=8;
  const fl=new T.Mesh(new T.PlaneGeometry(70,64),new T.MeshStandardMaterial({map:ft,roughness:.42,metalness:.05}));fl.rotation.x=-Math.PI/2;fl.position.z=20.75;fl.receiveShadow=true;S.add(fl);
  S.add(new T.HemisphereLight('#eef6ff','#2b3948',.62));
  const sp=new T.SpotLight('#fff3dc',1.15,120,.62,.6,1);sp.position.set(10,48,26);sp.target.position.set(0,0,12);sp.castShadow=true;sp.shadow.mapSize.set(1024,1024);S.add(sp,sp.target);
  // Lightweight fallback crowd stays visible if the arena photo cannot load.
  const pp=[],pc=[],q=new T.Color();for(let r=0;r<17;r++)for(let i=0;i<120;i++){const a=(-.5+i/119)*2.7,d=38+r*2.5;pp.push(Math.sin(a)*d+rnd(),1.5+r*2+rnd()*.7,12-Math.cos(a)*d);const b=rnd();q.set(b>.985?'#ffffff':b>.7?'#3f5a72':b>.4?'#1f2f3f':'#4d555e').multiplyScalar(b>.985?1:.75-r*.026);pc.push(q.r,q.g,q.b)}
  const dot=document.createElement('canvas');dot.width=dot.height=32;const dx=dot.getContext('2d');dx.fillStyle='#fff';dx.beginPath();dx.arc(16,10,7,0,7);dx.fill();dx.beginPath();dx.ellipse(16,30,14,13,0,0,7);dx.fill();
  const pg=new T.BufferGeometry();pg.setAttribute('position',new T.Float32BufferAttribute(pp,3));pg.setAttribute('color',new T.Float32BufferAttribute(pc,3));const fallbackCrowd=new T.Points(pg,new T.PointsMaterial({size:2.1,map:new T.CanvasTexture(dot),alphaTest:.5,vertexColors:true,fog:false}));S.add(fallbackCrowd);
  // Photographic spectator stands on an inward-facing curved arena bowl.
  // The photo is mirrored beyond the center section to avoid hard seams when the court is rotated.
  const arenaGeo=new T.CylinderGeometry(49,40,46,112,1,true,Math.PI*.20,Math.PI*1.60);
  const arenaMat=arenaMaterial(T);court.arenaMat=arenaMat;
  const arena=new T.Mesh(arenaGeo,arenaMat);
  arena.position.set(0,20,12);
  arena.visible=false;
  S.add(arena);
  new T.TextureLoader().load('arena-crowd.webp',texture=>{
    texture.wrapS=T.MirroredRepeatWrapping;
    texture.anisotropy=Math.min(8,R.capabilities.getMaxAnisotropy());
    arenaMat.uniforms.map.value=texture;
    arena.visible=true;
    fallbackCrowd.visible=false;
  },undefined,()=>console.warn('Arena photo unavailable; using the lightweight crowd.'));
  // Extend the shadowed concourse behind the painted court to the arena facade.
  const concourse=new T.Mesh(new T.PlaneGeometry(180,150),new T.MeshStandardMaterial({color:'#0f1419',roughness:.88}));
  concourse.rotation.x=-Math.PI/2;
  concourse.position.set(0,-.055,6);
  concourse.receiveShadow=true;
  S.add(concourse);
  court.front=frontRow(T,S,rnd);
  // basket
  const st=new T.MeshStandardMaterial({color:'#161c23',roughness:.6}),box=(w,h,d,X,Y,Z,m)=>{const o=new T.Mesh(new T.BoxGeometry(w,h,d),m);o.position.set(X,Y,Z);o.castShadow=true;S.add(o);return o};
  box(1.3,9.5,1.3,0,4.7,-9.6,st);const arm=box(.7,.7,6.8,0,10.6,-6.4,st);arm.rotation.x=-.2;
  const bb=document.createElement('canvas');bb.width=576;bb.height=336;const y=bb.getContext('2d');y.fillStyle='#e8f6fb';y.fillRect(0,0,576,336);y.fillStyle='#c8e6f0';y.beginPath();y.moveTo(0,0);y.lineTo(260,0);y.lineTo(90,336);y.lineTo(0,336);y.fill();y.strokeStyle='#12304a';y.lineWidth=18;y.strokeRect(9,9,558,318);y.lineWidth=10;y.strokeRect(192,140,192,142);
  const bt=new T.CanvasTexture(bb);bt.encoding=T.sRGBEncoding;const bo=box(6,3.5,.16,0,11.25,-1.35,new T.MeshStandardMaterial({map:bt,roughness:.25,transparent:true,opacity:.93}));
  const rim=new T.Mesh(new T.TorusGeometry(RIM_R,RIM_TUBE,12,48),new T.MeshStandardMaterial({color:'#f0571e',roughness:.4}));rim.rotation.x=Math.PI/2;rim.position.y=RIM_Y;rim.castShadow=true;S.add(rim);
  const nv=[];for(let i=0;i<12;i++)for(let j=0;j<4;j++)for(const s of[1,-1]){const rr=v=>.76-.3*Math.sqrt(v/4),a=(i+j*.5)*Math.PI/6,b=a+s*Math.PI/12;nv.push(Math.cos(a)*rr(j),10-j*.42,Math.sin(a)*rr(j),Math.cos(b)*rr(j+1),10-(j+1)*.42,Math.sin(b)*rr(j+1))}
  const ng=new T.BufferGeometry();ng.setAttribute('position',new T.Float32BufferAttribute(nv,3));court.net=new T.LineSegments(ng,new T.LineBasicMaterial({color:'#fff'}));court.netRest=Float32Array.from(nv);S.add(court.net);
  // ball skin
  const bc=document.createElement('canvas');bc.width=512;bc.height=256;const z=bc.getContext('2d');z.fillStyle='#d9691f';z.fillRect(0,0,512,256);for(let i=0;i<5200;i++){z.fillStyle=rnd()>.5?'#c45a16':'#e87f35';z.fillRect(rnd()*512,rnd()*256,2,2)}z.strokeStyle='#2a1408';z.lineWidth=7;z.beginPath();z.moveTo(0,128);z.lineTo(512,128);for(const u of[0,256,512]){z.moveTo(u,0);z.lineTo(u,256)}z.stroke();for(const u of[128,384]){z.beginPath();z.ellipse(u,128,62,96,0,0,7);z.stroke()}
  court.skin=new T.CanvasTexture(bc);court.skin.encoding=T.sRGBEncoding;court.skin.anisotropy=Math.min(8,R.capabilities.getMaxAnisotropy());
  // A subtle leather relief map gives the ball texture without an external asset.
  const bump=document.createElement('canvas');bump.width=512;bump.height=256;
  const bx=bump.getContext('2d');bx.fillStyle='#858585';bx.fillRect(0,0,512,256);
  for(let i=0;i<8500;i++){bx.fillStyle=i%2?'#aaaaaa':'#666666';bx.beginPath();bx.arc(rnd()*512,rnd()*256,.65+rnd()*.6,0,Math.PI*2);bx.fill();}
  court.bump=new T.CanvasTexture(bump);
  court.skins={boom:ballSkin(T,'#f4f7f8','#1d5f93'),long:ballSkin(T,'#f2c230','#12304a'),skip:ballSkin(T,'#8d9490','#767d79')};
  court.jumbo=jumbotron(T,S);
  court.group=new T.Group();S.add(court.group);
  const size=()=>{const W=host.clientWidth,H=host.clientHeight;if(!W||!H)return;R.setSize(W,H,false);C.aspect=W/H;C.fov=W/H<1?62:W/H<1.6?56:50;C.setViewOffset(W,H,0,-Math.round(H*(W/H<1?.13:.17)),W,H);court.W=W;court.H=H;court.jumbo.place(C,W,H);court.dirty=true};
  new ResizeObserver(size).observe(host);size();
  court.yaw=0;let d=null;const el=R.domElement;
  el.addEventListener('pointerdown',e=>d={x:e.clientX,y:e.clientY,w:court.yaw});el.addEventListener('pointermove',e=>{if(d)court.yaw=Math.max(-.7,Math.min(.7,d.w-(e.clientX-d.x)*.004))});
  el.addEventListener('pointerup',e=>{if(d&&Math.hypot(e.clientX-d.x,e.clientY-d.y)<8){const b=el.getBoundingClientRect(),m=[e.clientX-b.left,e.clientY-b.top];let best=null,bd=46;court.items.forEach((o,i)=>{const q=Math.hypot(o.sx-m[0],o.sy-m[1]);if(q<bd){bd=q;best=i}});if(best==null&&m[1]<court.jumbo.bottom){const k=m[0]<court.W/2?court.board.ai:court.board.bi;if(k>=0)best=k}if(best!=null)court.pick(best,true)}d=null});el.addEventListener('pointercancel',()=>d=null);
  court.still=matchMedia('(prefers-reduced-motion:reduce)').matches;court.t0=performance.now();court.ready=true;
  document.fonts&&document.fonts.load('900 40px "Big Shoulders Display"').then(()=>{x.fillStyle='#515c68';x.fillRect(-14,27.6,28,7.4);x.fillStyle='#bfe6ff';x.font='900 7px "Big Shoulders Display",Impact,sans-serif';x.fillText('DE GAME',0,34.3);ft.needsUpdate=true}).catch(()=>{});
  (function loop(now){requestAnimationFrame(loop);if(document.hidden||document.querySelector('#hero').hidden||scrollY>court.H+80)return;frame(now||performance.now())})();
}
// A shot uses a ballistic parabola, parameterized by actual elapsed time.
// The apex is intentionally held for an ungraded pick; that is a status,
// not a simulated outcome. Never infer a make or miss from probability.
function makeFlight(from,end,distance){
  const peak=Math.max(13.8+distance*.17,end.y+2);
  const up=Math.sqrt(2*(peak-from.y)/GRAVITY);
  const down=Math.sqrt(2*(peak-end.y)/GRAVITY);
  const duration=up+down, vy=GRAVITY*up;
  const velocity=end.clone().sub(from).divideScalar(duration).setY(vy);
  const at=t=>{const sec=clamp(t,0,1)*duration;
    return from.clone().addScaledVector(velocity,sec).setY(from.y+vy*sec-.5*GRAVITY*sec*sec);
  };
  return {at,duration,apexTime:up,apexT:up/duration,velocity,
    entryVelocity:velocity.clone().setY(-GRAVITY*down)};
}
// Deterministic, frame-rate-independent floor impacts. Each bounce loses
// vertical energy and horizontal speed. The final roll decays to rest.
function floorMotion(start,velocity,elapsed){
  let p=start.clone(),v=velocity.clone(),t=Math.max(0,elapsed);
  const g=GRAVITY;
  for(let i=0;i<10;i++){
    if(p.y<=BALL_R+1e-6&&Math.abs(v.y)<.8){
      const drag=2.35;
      return p.addScaledVector(v.clone().setY(0),(1-Math.exp(-drag*t))/drag).setY(BALL_R);
    }
    const hit=(v.y+Math.sqrt(v.y*v.y+2*g*Math.max(0,p.y-BALL_R)))/g;
    if(t<hit)return p.addScaledVector(v,t).setY(p.y-.5*g*t*t);
    p.addScaledVector(v,hit).setY(BALL_R);t-=hit;
    v.set(v.x*.80,(g*hit-v.y)*FLOOR_BOUNCE,v.z*.80);
  }
  return p.setY(BALL_R);
}
// A make crosses the center of the rim with its incoming velocity intact.
// The net dissipates forward motion so the ball falls through rather than
// clipping sideways through the metal; it then bounces off the floor.
function madePosition(o,elapsed){
  const u=Math.max(0,elapsed), netTime=.20;
  const v=o.entryVelocity, netLoss=.04;
  const netX=t=>netLoss*(1-Math.exp(-t/netLoss))*Math.exp(-t/.13);
  if(u<netTime){
    return o.end.clone().addScaledVector(v.clone().setY(0),netX(u))
      .setY(RIM_Y+v.y*.11*(1-Math.exp(-u/.11))-.5*GRAVITY*u*u);
  }
  const start=o.end.clone().addScaledVector(v.clone().setY(0),netX(netTime))
    .setY(RIM_Y+v.y*.11*(1-Math.exp(-netTime/.11))-.5*GRAVITY*netTime*netTime);
  const vy=v.y*Math.exp(-netTime/.11)-GRAVITY*netTime;
  // Net deflection sends the ball gently toward the shooter.
  const derivative=Math.exp(-netTime/.13)*(Math.exp(-netTime/netLoss)-(netLoss/.13)*(1-Math.exp(-netTime/netLoss)));
  const out=v.clone().setY(0).multiplyScalar(derivative).setY(vy);
  return floorMotion(start,out,u-netTime);
}
function layout(rows,g,skip=[]){
  const T=THREE,n=rows.length,now=performance.now();
  court.group.children.forEach(o=>{o.geometry?.dispose();o.material?.dispose();});
  court.group.clear();
  court.items=rows.map((r,i)=>{
    const cards=rows.filter(x=>!x.kind).length,m=clamp(r.kind?r.model:chance(r),.48,.72),d=r.kind==='long'?29:9+(.72-m)/.24*17;
    // bonus balls get their own spots: 30-point just right of the lane, long shot from way out
    const a=r.kind==='boom'?.2:r.kind==='long'?-.3:cards>1?(-1.12+2.24*i/(cards-1)):.5;
    const from=new T.Vector3(Math.sin(a)*d,6.25,Math.cos(a)*d*.95+1);
    const outward=from.clone().setY(0).normalize();
    const tangent=new T.Vector3(-outward.z,0,outward.x);
    const win=g[i]==='Win',loss=g[i]==='Loss';
    // Misses contact the top of the near rim, never pass through it.
    const missAngle=(i%3-1)*.22;
    const contact=outward.clone().multiplyScalar(Math.cos(missAngle))
      .addScaledVector(tangent,Math.sin(missAngle));
    const end=loss?contact.clone().multiplyScalar(RIM_R).setY(RIM_Y+BALL_R+RIM_TUBE):new T.Vector3(0,RIM_Y,0);
    const flight=makeFlight(from,end,from.clone().setY(0).distanceTo(end.clone().setY(0)));
    const axis=flight.velocity.clone().setY(0).normalize().cross(new T.Vector3(0,1,0)).normalize();
    const rebound=contact.clone().multiplyScalar(4.6+Math.min(3.2,d*.1))
      .addScaledVector(tangent,(i%2?1:-1)*(2+i%3*.55))
      .setY(Math.abs(flight.entryVelocity.y)*.37);
    const ball=new T.Mesh(new T.SphereGeometry(BALL_R,40,28),
      new T.MeshStandardMaterial({map:skip[i]?court.skins.skip:court.skins[r.kind]||court.skin,bumpMap:court.bump,bumpScale:.018,roughness:.8}));
    ball.castShadow=true;
    const col=skip[i]?'#9aa39d':!win&&!loss&&r.kind?(r.kind==='boom'?'#ffffff':'#f2c230'):win?'#bfe6ff':loss?'#ff5a4a':'#ffffff',N=72;
    const all=Array.from({length:N+1},(_,j)=>flight.at(j/N));
    const lengths=[0]; for(let j=1;j<=N;j++)lengths.push(lengths[j-1]+all[j].distanceTo(all[j-1]));
    const tube=new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3(all),72,.045,6),
      new T.MeshBasicMaterial({color:col,transparent:true,opacity:.55,depthWrite:false}));
    const ring=new T.Mesh(new T.RingGeometry(.84,1.06,40),new T.MeshBasicMaterial({color:'#0b141d'}));
    ring.rotation.x=-Math.PI/2;ring.position.set(from.x,.04,from.z);
    court.group.add(ball,tube,ring);
    return {kind:r.kind,skip:skip[i],ball,tube,ring,...flight,end,from,win,loss,a,outward,axis,rebound,lengths,i,
      t0:now+(court.still?-1e5:650+i*260)};
  });
}
function updateNet(deform){
  const attr=court.net.geometry.attributes.position,rest=court.netRest,arr=attr.array;
  const f=deform?.strength||0,offset=deform?.offset;
  for(let k=0;k<arr.length;k+=3){
    const y=rest[k+1],depth=clamp((RIM_Y-y)/1.68,0,1);
    const follow=Math.sin(depth*Math.PI*.75)*f;
    arr[k]=rest[k]*(1+.29*follow)+(offset?.x||0)*.55*follow;
    arr[k+1]=y-.14*follow;
    arr[k+2]=rest[k+2]*(1+.29*follow)+(offset?.z||0)*.55*follow;
  }
  attr.needsUpdate=true;
}
function frame(now){
  const T=THREE,C=court.C,e=court.still?1:1-Math.pow(1-Math.min(1,(now-court.t0)/1900),3),tall=court.W/court.H<1;
  const sway=court.still?0:Math.sin(now/5200)*.05,yaw=court.yaw+sway+(1-e)*.9,D=(tall?39:41)-(1-e)*14;
  C.position.set(Math.sin(yaw)*D,(tall?18:12)+(1-e)*16,Math.cos(yaw)*D+4);C.lookAt(0,tall?8.6:8.4,5);C.updateMatrixWorld();
  let deform=null,cheer=0;const labs=document.querySelectorAll('.lab'),used=[];
  for(const o of court.items){
    const s=Math.max(0,(now-o.t0)/1000),b=o.ball,done=o.win||o.loss,F=o.duration;
    // Slow just the last tenth of a pending shot into its intentionally
    // suspended state. Resolved shots use uninterrupted ballistic time.
    let shotTime=s;
    if(!done){
      const stop=o.apexTime,soft=Math.min(.16,stop*.35);
      if(s>stop-soft){
        const q=clamp((s-(stop-soft))/(soft*2),0,1);
        shotTime=stop-soft+soft*(2*q-q*q);
      }
    }
    const t=clamp(shotTime/F,0,1),f=Math.max(0,s-F);
    if(!done||s<F){
      b.position.copy(o.at(t));
    }else if(o.win){
      if(!court.still&&!o.skip)cheer=Math.max(cheer,Math.min(1,f*5)*clamp((4.4-f)/1.8,0,1));
      b.position.copy(madePosition(o,f));
      if(!court.still&&f<.65){
        const strength=f<.20?Math.sin(Math.PI*f/.40):Math.cos((f-.20)*18)*Math.exp(-(f-.20)*8);
        if(!deform||Math.abs(strength)>Math.abs(deform.strength))deform={strength,offset:b.position.clone().setY(0)};
      }
    }else b.position.copy(floorMotion(o.end,o.rebound,f));
    b.scale.setScalar(BALL_SHOW);b.position.y=Math.max(b.position.y,BALL_R*BALL_SHOW);
    // Backspin is a rotation about the plane of the actual flight, not
    // a frame-count-based spin. Selection never enlarges the ball physically.
    const initial=o.i*.73,spin=initial+FLIGHT_SPIN*Math.min(shotTime,F);
    b.quaternion.setFromAxisAngle(o.axis,spin);
    if(done&&s>=F){
      const bounceAxis=o.outward.clone().cross(new T.Vector3(0,1,0)).normalize();
      const postSpin=(o.loss?10:5)*(1-Math.exp(-f*.9))/.9;
      b.quaternion.premultiply(new T.Quaternion().setFromAxisAngle(bounceAxis,postSpin));
    }
    const j=t*(o.lengths.length-1),lo=Math.floor(j),hi=Math.min(lo+1,o.lengths.length-1);
    const ratio=(o.lengths[lo]+(o.lengths[hi]-o.lengths[lo])*(j-lo))/o.lengths[o.lengths.length-1];
    o.tube.geometry.setDrawRange(0,Math.floor(72*ratio)*36);
    const selected=o.i===court.sel;
    o.tube.material.opacity=selected?.76:.27;
    o.ring.material.color.set(selected?'#bfe6ff':'#0b141d');
    const v=(done&&s>=F?o.at(o.apexT):b.position.clone()).project(C),q=b.position.clone().project(C);
    o.sx=(q.x+1)/2*court.W;o.sy=(1-q.y)/2*court.H;
    const L=labs[o.i];
    if(L){
      const w=L.offsetWidth;let lx=Math.max(4,Math.min(court.W-w-4,(v.x+1)/2*court.W-w/2));
      L.style.visibility=selected||(!done&&(court.items.length<8||o.kind))?'visible':'hidden';
      let ly=Math.max(court.jumbo.bottom+4,(1-v.y)/2*court.H+(done&&s>=F?-34:16));
      if(o.kind==='long'&&!(done&&s>=F)){if(o.sy-42>court.jumbo.bottom)ly=o.sy-42;else{lx=Math.max(4,o.sx-w-16);ly=Math.max(court.jumbo.bottom+4,o.sy-14)}} // tag sits above the long shot, or beside it when the Jumbotron is close
      for(let k=0;k<9&&L.style.visibility==='visible';k++){
        const u=used.find(u=>Math.abs(u[1]-ly)<26&&lx<u[0]+u[2]+4&&u[0]<lx+w+4); if(!u)break;
        const d=u[0]+u[2]+5-lx; if(d>0&&d<34&&lx+d+w<court.W)lx+=d; else ly+=27;
      }
      if(L.style.visibility==='visible')used.push([lx,ly,w]);
      L.style.transform=`translate(${lx}px,${ly}px)`;L.classList.toggle('on',selected);
    }
  }
  const clock=court.still?0:now/1000%1000;
  court.arenaMat.uniforms.time.value=clock;court.arenaMat.uniforms.cheer.value=cheer;court.front.tick(clock,cheer);
  court.jumbo.tick(clock,cheer);
  updateNet(deform);court.R.render(court.S,C);
}
// The arena photo, brought to life: on a make the people in it bounce, the lights lift and cameras flash.
function arenaMaterial(T){
  return new T.ShaderMaterial({side:T.BackSide,uniforms:{map:{value:null},time:{value:0},cheer:{value:0}},
    vertexShader:`varying vec2 vU;void main(){vU=vec2(uv.x*3.-1.,uv.y);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,
    fragmentShader:`uniform sampler2D map;uniform float time,cheer;varying vec2 vU;
      float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
      float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
      void main(){
        float low=smoothstep(.60,.55,vU.y)*smoothstep(.0,.05,vU.y),up=smoothstep(.69,.71,vU.y)*smoothstep(.81,.78,vU.y),crowd=max(low,up);
        // the two staircases stay still
        float mx=mod(vU.x,2.);mx=mx>1.?2.-mx:mx;mx=min(mx,1.-mx);float st=clamp((.56-vU.y)/.45,-.1,1.2),off=abs(mx-(.2-st*.185));float still=smoothstep(.035+.045*st,.06+.06*st,off);
        float near=1.-clamp(vU.y/.6,0.,1.);vec2 g=vU*mix(vec2(46.,34.),vec2(15.,12.),near);
        float ph=n(g)*6.283;vec2 u=vU;
        u.y-=still*crowd*mix(.003,.017,near*near)*(cheer*abs(sin(time*6.2+ph))+.05*sin(time*.9+ph));
        u.x+=still*crowd*mix(.0006,.003,near)*(cheer*sin(time*5.+ph*1.7)+.35*sin(time*.6+ph));
        vec3 c=texture2D(map,u).rgb*.9;
        float led=smoothstep(.12,.3,c.g-c.r)*smoothstep(.62,.64,vU.y)*smoothstep(.73,.71,vU.y);
        c=mix(c,vec3(.42,.66,.84)*(.6+.45*sin(vU.x*40.-time*9.)*cheer+.25*cheer),led*.85);
        // green seats, rails and shirts in the photo become slate navy
        float lum=dot(c,vec3(.3,.59,.11));float gr=(1.-led)*smoothstep(.004,.022,c.g-c.r*1.04)*smoothstep(1.16,1.02,c.b/max(c.g,.01))*smoothstep(.62,.45,lum);c=mix(c,vec3(lum*.62,lum*.86,lum*1.22+.01),gr);
        c*=1.+cheer*(.38*crowd+.12);
        float k=floor(time*8.);vec2 q=vU*vec2(64.,44.),id=floor(q);float on=step(1.-.0006-cheer*.012,h(id+k*vec2(3.7,9.1)))*crowd;
        vec2 o=fract(q)-.5;float d=length(o*vec2(1.,1.));c+=on*(smoothstep(.16,.0,d)*1.5+smoothstep(.5,.0,d)*.4)*vec3(.92,.97,1.);
        gl_FragColor=vec4(c,1.);}`});
}
// Out-of-focus fans right behind a lit board. Heads only until a shot drops, then hands go up.
function frontRow(T,S,rnd){
  const W=128,H=160,c=document.createElement('canvas');c.width=W*8;c.height=H*2;const x=c.getContext('2d');
  const cloth=['#12161a','#1b2126','#23292e','#16304a','#24425c','#1a2233','#3a3f42','#241a1a'],skin=['#8d6a50','#7a583f','#5f412c','#432c1d','#99775c'],hair=['#0c0a09','#14100d','#241912','#4a3a28'];
  for(let i=0;i<8;i++){const sh=cloth[i],sk=skin[Math.floor(rnd()*5)],hr=hair[Math.floor(rnd()*4)],w=31+rnd()*7,long=rnd()<.35,cap=rnd()<.3,open=rnd()<.6;
    for(let up=0;up<2;up++){x.save();x.beginPath();x.rect(i*W+4,up*H+4,W-8,H-8);x.clip();x.translate(i*W+64,up*H);x.filter='blur(1.6px)';x.lineCap='round';
      const y=up?66:52,line=(pts,wd,col)=>{x.strokeStyle=col;x.lineWidth=wd;x.beginPath();x.moveTo(...pts[0]);x.quadraticCurveTo(...pts[1],...pts[2]);x.stroke()};
      if(up)for(const q of[-1,1]){line([[q*(w-4),y+40],[q*(w+16),y+8],[q*(w+6),y-14]],14,sh);line([[q*(w+6),y-14],[q*(w+3),y-26],[q*(w-3),y-40]],9,sk);x.fillStyle=sk;x.beginPath();x.ellipse(q*(w-4),y-47,open?8:7,open?10:7,0,0,7);x.fill()}
      if(long){x.fillStyle=hr;x.beginPath();x.ellipse(0,y+10,22,33,0,0,7);x.fill()}
      x.fillStyle=sh;x.beginPath();x.moveTo(-9,y+22);x.bezierCurveTo(-w*.6,y+27,-w-2,y+30,-w-3,y+56);x.lineTo(-w,H);x.lineTo(w,H);x.lineTo(w+3,y+56);x.bezierCurveTo(w+2,y+30,w*.6,y+27,9,y+22);x.fill();
      const g=x.createLinearGradient(-16,0,16,0);g.addColorStop(0,sk);g.addColorStop(1,'#1c120b');x.fillStyle=g;x.beginPath();x.ellipse(0,y,15.5,20.5,0,0,7);x.fill();x.fillRect(-7,y+12,14,14);
      x.fillStyle=cap?sh:hr;x.beginPath();x.ellipse(0,y-8,17,17,0,Math.PI,0);x.fill();if(cap)x.fillRect(-19,y-9,38,4);
      x.fillStyle='#0b0705';x.globalAlpha=.55;x.fillRect(-9,y-3,6,2.5);x.fillRect(3,y-3,6,2.5);if(up){x.beginPath();x.ellipse(0,y+10,4.5,4,0,0,7);x.fill()}x.restore()}}
  const p=[],m=[],A=1.36;
  for(const [d,y,l] of[[37.6,1.5,.62],[35.1,.35,.8]])for(let a=-A;a<A;a+=2.05/d){if(rnd()<.07)continue;const b=a+(rnd()-.5)*.012;p.push(Math.sin(b)*d,y+rnd()*.3,12-Math.cos(b)*d);m.push(rnd(),Math.floor(rnd()*8),l*(.8+rnd()*.35),rnd()<.5?-1:1)}
  const g=new T.InstancedBufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute([-.5,0,0,.5,0,0,.5,1,0,-.5,1,0],3));g.setAttribute('uv',new T.Float32BufferAttribute([0,0,1,0,1,1,0,1],2));g.setIndex([0,1,2,0,2,3]);
  g.setAttribute('at',new T.InstancedBufferAttribute(new Float32Array(p),3));g.setAttribute('meta',new T.InstancedBufferAttribute(new Float32Array(m),4));g.instanceCount=p.length/3;
  const mat=new T.ShaderMaterial({transparent:true,depthWrite:false,uniforms:{map:{value:new T.CanvasTexture(c)},time:{value:0},cheer:{value:0}},
    vertexShader:`attribute vec3 at;attribute vec4 meta;uniform float time,cheer;varying vec2 vU,vQ;varying float vL;
      void main(){float up=step(meta.x*.8+.08,cheer),ph=meta.x*41.;vQ=uv;vL=meta.z*(1.+.35*cheer);float ux=meta.w<0.?1.-uv.x:uv.x;vU=vec2((meta.y+ux)/8.,(uv.y+1.-up)/2.);
      vec3 f=normalize(vec3(cameraPosition.x-at.x,0.,cameraPosition.z-at.z)),r=vec3(f.z,0.,-f.x);
      vec3 w=at+r*(position.x*3.2+position.y*(sin(time*(.5+meta.x)+ph)*.06+up*sin(time*6.+ph)*.12))+vec3(0.,position.y*4.+up*(.7+.55*abs(sin(time*6.2+ph))),0.);
      gl_Position=projectionMatrix*viewMatrix*vec4(w,1.);}`,
    fragmentShader:`uniform sampler2D map;varying vec2 vU,vQ;varying float vL;void main(){vec4 c=texture2D(map,vU,1.1);if(c.a<.02)discard;gl_FragColor=vec4(c.rgb*vL*mix(.55,1.15,vQ.y),smoothstep(.0,.8,c.a));}`});
  const fans=new T.Mesh(g,mat);fans.frustumCulled=false;fans.renderOrder=-2;S.add(fans);
  const b=document.createElement('canvas');b.width=1024;b.height=64;const y=b.getContext('2d'),paint=()=>{y.fillStyle='#0e2a42';y.fillRect(0,0,1024,64);y.fillStyle='#bfe6ff';y.font='900 50px "Big Shoulders Display",Impact,sans-serif';y.textBaseline='middle';for(let i=0;i<4;i++){y.fillText('DE GAME',i*256+18,35);y.beginPath();y.arc(i*256+214,32,10,0,7);y.fill()}};paint();
  const t=new T.CanvasTexture(b);t.encoding=T.sRGBEncoding;t.wrapS=T.RepeatWrapping;t.anisotropy=8;t.repeat.set(-2.25,1);
  const bm=new T.MeshBasicMaterial({map:t,side:T.BackSide,fog:false}),ring=(rad,h,Y,mm)=>{const o=new T.Mesh(new T.CylinderGeometry(rad,rad,h,96,1,true,Math.PI-1.42,2.84),mm);o.position.set(0,Y,12);o.renderOrder=-1;S.add(o)};
  ring(33,2.5,1.3,bm);ring(33,.16,2.63,new T.MeshBasicMaterial({color:'#bfe6ff',side:T.BackSide}));
  document.fonts&&document.fonts.load('900 40px "Big Shoulders Display"').then(()=>{paint();t.needsUpdate=true}).catch(()=>{});
  return{tick(time,cheer){mat.uniforms.time.value=time;mat.uniforms.cheer.value=cheer;t.offset.x=time/34%1;bm.color.setScalar(.72+.28*cheer*(.5+.5*Math.sin(time*14)))}};
}
function ballSkin(T,a,b){
  const c=document.createElement('canvas');c.width=512;c.height=256;const x=c.getContext('2d');x.fillStyle=a;x.fillRect(0,0,512,256);
  x.fillStyle=b;for(const u of[128,384]){x.beginPath();x.ellipse(u,128,62,96,0,0,7);x.fill()}x.strokeStyle='#1a1214';x.lineWidth=7;
  x.beginPath();x.moveTo(0,128);x.lineTo(512,128);for(const u of[0,256,512]){x.moveTo(u,0);x.lineTo(u,256)}x.stroke();for(const u of[128,384]){x.beginPath();x.ellipse(u,128,62,96,0,0,7);x.stroke()}
  const t=new T.CanvasTexture(c);t.encoding=T.sRGBEncoding;t.anisotropy=8;return t;
}
// Center-hung Jumbotron: the record scrolls across the top, top play on the left, top 30-point player on the right.
function jumbotron(T,S){
  const G=new T.Group();S.add(G);const F='"Big Shoulders Display",Impact,sans-serif',cv=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c};
  const main=cv(1280,440),good=cv(1280,440),tick=cv(2048,96),tex=c=>{const t=new T.CanvasTexture(c);t.encoding=T.sRGBEncoding;t.anisotropy=8;t.minFilter=T.LinearFilter;t.generateMipmaps=false;return t};
  const tm=tex(main),tg=tex(good),tt=tex(tick);tt.wrapS=T.RepeatWrapping;
  const flat=o=>new T.MeshBasicMaterial({fog:false,...o}),add=(w,h,x,y,z,m,ro)=>{const o=new T.Mesh(new T.PlaneGeometry(w,h),m);o.position.set(x,y,z);o.renderOrder=ro;G.add(o);return o};
  // unit size: 10 wide, 4.36 tall
  const shell=new T.Mesh(new T.BoxGeometry(10.3,4.66,2.2),flat({color:'#11161c'}));shell.position.z=-1.14;G.add(shell);
  for(const q of[-1,1]){const o=new T.Mesh(new T.CylinderGeometry(.05,.05,14,6),flat({color:'#252c34'}));o.position.set(q*3.4,9.2,-1.1);G.add(o)}
  const screen=add(10,3.44,0,-.46,.01,flat({map:tm}),0),strip=add(10,.86,0,1.75,.01,flat({map:tt}),0);add(10,.05,0,1.29,.02,flat({color:'#bfe6ff'}),0);
  const fit=(x,t,w,s,wt=900)=>{do{x.font=`${wt} ${s}px ${F}`;s-=3}while(x.measureText(t).width>w&&s>24)};
  const draw=()=>{const B=court.board;if(!B)return;let x=main.getContext('2d');x.textBaseline='alphabetic';
    if(B.off){x.fillStyle='#12304a';x.fillRect(0,0,1280,440);x.textAlign='center';x.fillStyle='#fff';fit(x,'There is no NBA today',1180,170);x.fillText('There is no NBA today',640,200);
      x.fillStyle='#bfe6ff';fit(x,'enjoy your day :)',1100,130);x.fillText('enjoy your day :)',640,360);tm.needsUpdate=true}else
    {[[B.a,0,'#12304a','#bfe6ff'],[B.b,640,'#15191f','#ffd23f']].forEach(([p,X,bg,hi])=>{x.fillStyle=bg;x.fillRect(X,0,640,440);x.fillStyle=hi;x.textAlign='left';fit(x,p.title,560,62,700);x.fillText(p.title,X+34,74);
      x.fillStyle='#fff';fit(x,p.name,572,130);x.fillText(p.name,X+34,192);
      x.fillStyle='#fff';fit(x,p.line,572,78,700);x.fillText(p.line,X+34,280);
      if(p.res==='Win'||p.res==='Loss'){x.fillStyle=p.res==='Win'?'#bfe6ff':'#ff8a8a';x.font=`900 84px ${F}`;x.fillText(p.res==='Win'?'Made it':'Missed',X+34,406)}
      else if(p.big){x.fillStyle='#e6e8ec';x.font=`700 54px ${F}`;x.fillText(p.res?'Did not play':'Model chance',X+34,400)}
      if(p.big){x.fillStyle=hi;x.textAlign='right';x.font=`900 142px ${F}`;x.fillText(p.big,X+610,408)}});
    x.fillStyle='#080b10';x.fillRect(636,0,8,440);tm.needsUpdate=true}
    x=good.getContext('2d');x.fillStyle='#bfe6ff';x.fillRect(0,0,1280,440);x.fillStyle='#0b141d';x.textAlign='center';x.font=`900 330px ${F}`;x.fillText("IT'S GOOD",640,338);tg.needsUpdate=true;
    x=tick.getContext('2d');x.fillStyle='#0b0f14';x.fillRect(0,0,2048,96);x.textAlign='left';x.textBaseline='middle';
    let s=84,W;const gap=46;do{x.font=`900 ${s}px ${F}`;W=B.rec.reduce((a,t)=>a+x.measureText(t).width+gap*(/^[+−]/.test(t)?.6:1.6),0);s-=2}while(W>2048);
    let X=10;B.rec.forEach(t=>{const u=/^[+−]/.test(t);x.fillStyle=u?(t[0]==='+'?'#7be39a':'#ff9a8c'):'#fff';if(!u&&X>20){x.fillStyle='#bfe6ff';x.fillRect(X-gap*.95,40,14,14);x.fillStyle='#fff'}x.fillText(t,X,52);X+=x.measureText(t).width+gap*(u?1.6:.6)});
    tt.repeat.set(10/.86*96/2048,1);tt.needsUpdate=true};
  document.fonts&&Promise.all([document.fonts.load(`900 40px ${F}`),document.fonts.load(`700 40px ${F}`)]).then(draw).catch(()=>{});
  const J={bottom:0,draw,
    // sized and placed from the screen, so it fills the top on a phone and stays in proportion on a desktop
    place(C,W,H){const tall=W/H<1,D=tall?39:41,P=C.position.clone(),Q=C.quaternion.clone();C.position.set(0,tall?18:12,D+4);C.lookAt(0,tall?8.6:8.4,5);C.updateMatrixWorld();
      const w=Math.min(W-22,520,H*(tall?.8:.66)),h=w*.466,top=tall?8:12,cy=top+h/2,Z=-3,ray=y=>{const v=new T.Vector3(0,1-2*y/H,.5).unproject(C).sub(C.position);return C.position.clone().addScaledVector(v,(Z-C.position.z)/v.z)};
      const p=ray(cy),dist=p.clone().sub(C.position).dot(new T.Vector3(0,0,-1).applyQuaternion(C.quaternion)),px=2*dist*Math.tan(C.fov*Math.PI/360)/H;
      G.scale.setScalar(w*px/10.3);G.position.copy(p);J.bottom=top+h;C.position.copy(P);C.quaternion.copy(Q);C.updateMatrixWorld()},
    tick(time,cheer){tt.offset.x=time*.055%1;const g=cheer>.45;screen.material.map=g?tg:tm;screen.material.color.setScalar(g?.82+.18*Math.sin(time*16):1)}};
  return J;
}
