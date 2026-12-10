function makeRunner(o){
  const mat=c=>o.mat(c);
  const C=(r1,r2,h,c,seg=12)=>new THREE.Mesh(new THREE.CylinderGeometry(r1,r2,h,seg),mat(c)),Sp=(r,c)=>new THREE.Mesh(new THREE.SphereGeometry(r,16,12),mat(c));
  const G=()=>new THREE.Group(),at=(m,x,y,z)=>{m.position.set(x,y,z);return m};
  const shirt=o.shirt,shorts=o.shorts??0x2E2D33,skin=o.skin??0xE2B497,hair=o.hair??0x2A2522,shoe=o.shoe??0xF7F3EE;
  const g=G(),hips=at(G(),0,.92,0);g.add(hips);
  const pelvis=C(.15,.14,.2,shorts);pelvis.scale.z=.72;hips.add(pelvis);
  const spine=at(G(),0,.08,0);hips.add(spine);
  const chest=at(C(.175,.135,.46,shirt),0,.25,0);chest.scale.z=.62;spine.add(chest);
  const shoulders=at(Sp(.17,shirt),0,.46,0);shoulders.scale.set(1.08,.42,.62);spine.add(shoulders);
  spine.add(at(C(.048,.055,.1,skin),0,.56,0));
  const head=at(G(),0,.61,0);spine.add(head);
  const skull=at(Sp(.112,skin),0,.11,-.01);skull.scale.set(.92,1.1,1);head.add(skull);
  const hairM=at(new THREE.Mesh(new THREE.SphereGeometry(.118,16,10,0,Math.PI*2,0,Math.PI*.55),mat(hair)),0,.13,.012);hairM.scale.set(.95,1.05,1.05);head.add(hairM);
  const arm=sd=>{const sh=at(G(),sd*.2,.44,0);spine.add(sh);sh.add(at(C(.062,.056,.11,shirt),0,-.045,0));sh.add(at(C(.048,.04,.27,skin),0,-.15,0));
    const el=at(G(),0,-.29,0);sh.add(el);el.add(Sp(.042,skin));el.add(at(C(.04,.032,.24,skin),0,-.12,0));el.add(at(Sp(.046,skin),0,-.26,-.005));return{sh,el}};
  const leg=sd=>{const hip=at(G(),sd*.088,-.04,0);hips.add(hip);hip.add(at(C(.088,.08,.19,shorts),0,-.08,0));hip.add(at(C(.074,.054,.42,skin),0,-.22,0));
    const knee=at(G(),0,-.43,0);hip.add(knee);knee.add(Sp(.055,skin));knee.add(at(C(.054,.036,.41,skin),0,-.2,0));
    const ankle=at(G(),0,-.41,0);knee.add(ankle);const f=at(new THREE.Mesh(new THREE.BoxGeometry(.095,.075,.25),mat(shoe)),0,-.035,-.055);ankle.add(f);
    const sole=at(new THREE.Mesh(new THREE.BoxGeometry(.1,.02,.26),mat(o.ghost?shoe:0x2E2D33)),0,-.075,-.055);ankle.add(sole);return{hip,knee,ankle}};
  const L=leg(-1),R=leg(1),AL=arm(-1),AR=arm(1);
  const disk=new THREE.Mesh(new THREE.CircleGeometry(o.ghost?.7:.45,28),new THREE.MeshBasicMaterial({color:o.ghost?0xF5532D:0x1E1D22,transparent:true,opacity:o.ghost?.28:.2,depthWrite:false}));
  disk.rotation.x=-Math.PI/2;disk.position.y=.02;g.add(disk);
  g.scale.setScalar(1.12);g.userData={hips,spine,head,body:spine,chest,L,R,AL,AR,ph:Math.random()*6,amp:0};return g}
/* 달리기 동작: 한 주기 = 두 걸음. 허벅지 앞뒤 스윙, 공중에서 무릎 접기, 발목 밀어내기,
   반대쪽 팔 흔들기(팔꿈치 약 80°), 상체 앞기울임과 비틀기, 착지 때 낮아지는 상하 움직임 */
function animateRunner(g,speed,dt){
  const u=g.userData,run=speed>.4;u.amp+=((run?Math.min(1.1,.7+speed*.1):0)-u.amp)*Math.min(1,dt*4);
  u.ph+=dt*(run?2*Math.PI*Math.min(1.65,1.25+speed*.07):0);const A=u.amp,ph=u.ph;
  const leg=(l,q)=>{const s=Math.sin(q),c=Math.cos(q);l.hip.rotation.x=(.1+.62*s)*A;
    l.knee.rotation.x=-(.12+.25*A+1.15*Math.pow(Math.max(0,c),1.5)*A);l.ankle.rotation.x=(.28*Math.sin(q-.7)-.05)*A};
  leg(u.L,ph);leg(u.R,ph+Math.PI);
  const arm=(a,q,sd)=>{a.sh.rotation.x=-.6*Math.sin(q)*A+.05;a.sh.rotation.z=sd*(.08+.06*A);a.el.rotation.x=.2+(1.15+.18*Math.sin(q))*A;a.el.rotation.z=-sd*.12*A};
  arm(u.AL,ph,-1);arm(u.AR,ph+Math.PI,1);
  u.spine.rotation.x=-(.04+.12*A);u.spine.rotation.y=.13*Math.sin(ph)*A;u.hips.rotation.y=-.09*Math.sin(ph)*A;
  u.hips.position.y=.92-.04*A+.055*Math.abs(Math.sin(ph))*A;u.head.rotation.x=(.04+.1*A);u.head.rotation.y=-.1*Math.sin(ph)*A}
