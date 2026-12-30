const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),out=x=>1-Math.pow(1-cl(x),3),io=x=>{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2},bk=x=>{x=cl(x);const c=1.3;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const win=(t,a,b,f=.45)=>io((t-T(a))/f)*(1-io((t-T(b))/f));
// logo: [masa sumber, x, y, skala, legap]
const KF=[[-2,960,430,1.75,1],[2.5,560,545,2.15,1],[8.2,430,545,1.9,0],[14.4,800,640,1.05,0],[14.7,800,640,1.05,1],[19.5,320,545,1.2,1],[30.1,200,545,1.1,0],[37.5,960,420,1.4,0],[37.7,960,400,1.65,1],[42.0,620,545,2.2,1],[46.2,960,560,2.25,1],[52.15,845,1180,5,1],[68.6,330,545,1.9,1],[81.8,584,470,1.9,1],[1090.2,960,400,1.6,1],[1095.2,960,330,1.2,0],[1135.2,960,470,1.1,0],[1135.9,960,440,1.45,1],[1141.3,960,430,1.55,1],[94.05,564,500,2,1]];
const TX=$$('.a'),kp=$$('.kp'),bj=$$('.bj'),hr=$$('.hr'),BJ=[[186,152],[221.5,139.5],[217.3,165.2],[247.2,168.3],[192.5,180],[225.2,188.5]];
const KL=$$('#call path'),kad=$$('.kad'),st=$$('.st'),tit=$$('.tit'),kr=$$('.kr'),td=$$('.td'),tt=$$('.tt');
function render(t){
 const wP=win(t,46.4,52.1),wB=win(t,52.3,68.5),wS=win(t,68.7,81.7);
 let p=KF[0].slice(1);for(let i=1;i<KF.length;i++){const u=io((t-T(KF[i][0]))/(KF[i][0]<0?1:.95));p=p.map((v,j)=>v+(KF[i][j+1]-v)*u)}
 let [x,y,s,o]=p;const beat=Math.exp(-Math.pow(((t%1.5)-.2)/.09,2));y+=Math.sin(t*.9)*4;
 $('#mark').setAttribute('transform',`translate(${x} ${y}) scale(${s}) rotate(${Math.sin(t*.6)*.8*(1-wB)*(1-win(t,81.9,88.3))*(1-io((t-T(94.05))/.9))}) translate(-190 -283)`);$('#mark').style.opacity=o;
  $('#batang').style.opacity=out((t-.15)/.8)*(1-Math.max(.75*wP,.93*wB));
 const pt=[47.95,49.1,50.45,51.55];
 kp.forEach((e,i)=>{const b=bk((t-.45-i*.2)/1.0),r=(1-out((t-.45-i*.2)/1.1))*[55,-10,-60][i];
  const h=win(t,pt[i],pt[i+1]-.1,.3),pre=win(t,46.5,47.8,.3),all=io((t-T(51.5))/.3);const sc=b*(1+.05*h);
  e.setAttribute('transform',`translate(210 165) rotate(${r}) scale(${Math.max(sc,.001)}) translate(-210 -165)`);
  let op=cl((t-.45-i*.2)/.2);op*=1-wP*.72*(1-Math.max(h,pre,all));op*=1-.72*wB-.6*wS;e.style.opacity=op});
 bj.forEach((e,i)=>{const b=bk((t-1.35-i*.07)/.45)*(1+wB*(.12+.1*Math.sin(t*3+i*1.1)));const[a,c]=BJ[i];e.setAttribute('transform',`translate(${a} ${c}) scale(${Math.max(b,.001)}) translate(${-a} ${-c})`);
  const q=e.firstElementChild;q.setAttribute('stroke','#86f5d3');const g=io((t-T([57.18,61.63,58.51,62.75,60.51,63.95][i]))/.35)*wB;q.setAttribute('fill',g>.01?`rgb(${23+13*g},${21+190*g},${26+150*g})`:'#17151A');q.setAttribute('stroke-width',1.6*wB);e.style.opacity=1-.6*wS-.5*wP});
 // nama logo
 const nm=T(83.8),en=T(94.2),off=1-io((t-T(87.9))/.4);
 hr.forEach((e,i)=>{const d=i<6?i*.07:.55+(i-6)*.06,a=t<en-.3?out((t-nm-d)/.6)*off:out((t-en-.35-d*.8)/.6);e.style.opacity=a;e.setAttribute('transform',`translate(0 ${(1-a)*16})`)});
 $('#jab').style.opacity=out((t-en-1.4)/.7);
 // teks
 for(const e of TX){const a=T(+e.dataset.a),b=T(+e.dataset.b),i=out((t-a)/.6),z=1-io((t-b)/.35);const v=cl((t-a)/.45)*z;e.style.display=v>0?'':'none';e.style.opacity=v;e.setAttribute('transform',`translate(0 ${(1-i)*38})`)}
 // ilustrasi
 let w=win(t,8.4,14.3);const pod=$('#pod');pod.style.opacity=w;pod.setAttribute('transform',`translate(${60-40*(1-out((t-T(8.4))/.9))} ${-20}) rotate(${Math.sin(t*.8)*1.2} 430 800)`);
 tit.forEach((e,i)=>{const u=((t*.42+i*.37)%1),X=[372,424,486][i],Y=[525,535,525][i];e.setAttribute('transform',`translate(${X} ${Y+Math.max(0,u-.45)*Math.max(0,u-.45)*900}) scale(${cl(u/.4)})`);e.style.opacity=1-cl((u-.85)/.15)});
 w=win(t,14.6,19.5);$('#bulan').style.opacity=w;$('#bulan').setAttribute('transform',`translate(0 ${(1-out((t-T(14.6))/1.2))*70})`);
 st.forEach((e,i)=>e.style.opacity=w*(.45+.55*Math.sin(t*1.7+i*2.1)**2));
 w=win(t,21.4,30.0);$('#kel').style.opacity=w;$('#anak').style.opacity=w;
 kr.forEach((e,i)=>{const g=bk((t-T(24.2)-i*.18)/.7);e.setAttribute('transform',`translate(${e.dataset.x} ${e.dataset.y}) rotate(${(i-2)*9}) scale(${Math.max(g,.001)})`)});
 const ks=[33.35,34.4,35.55,37.5];kad.forEach((e,i)=>{const a=T(31+i*.15),v=out((t-a)/.6)*(1-io((t-T(37.4))/.4)),h=win(t,ks[i],i==2?40:ks[i+1],.3),sc=(.9+.1*bk((t-a)/.6))*(1+.045*h);e.style.opacity=v*(.55+.45*h);e.setAttribute('transform',`translate(${e.dataset.x} 485) scale(${sc}) translate(${-e.dataset.x} -485)`);e.firstElementChild.setAttribute('stroke-width',2+5*h)});
 KL.forEach(e=>{const u=io((t-T(+e.dataset.a))/.5);e.setAttribute('stroke-dasharray',`${u} 2`);e.style.opacity=u>0?1-io((t-T(e.classList.contains('jl')?68.3:52.1))/.3):0});
 // garis masa
 const te=[8.4,14.7,19.9,30.6],tw=win(t,8.4,37.5);$('#tl').style.opacity=tw;let pr=0;te.forEach((a,i)=>{const u=io((t-T(a))/.8);if(i)pr+=u;td[i].setAttribute('fill',u>.5?'#24f0c8':'#0b3f42');td[i].setAttribute('stroke','#24f0c8');td[i].setAttribute('stroke-width',4);const act=u*(i<3?1-io((t-T(te[i+1]))/.8):1);td[i].setAttribute('r',13+9*act);tt[i].style.opacity=.45+.55*act});$('#tlp').setAttribute('x2',360+400*pr);
 // nadi
 $('#ecg').style.opacity=0;
 // enam logo modul
 const fi=(e,k=.4)=>cl((t-T(+e.dataset.a))/k),fo=e=>1-io((t-T(+e.dataset.b))/.3);
 $$('.mod').forEach(e=>{const a=T(+e.dataset.a),v=fi(e)*fo(e);e.style.display=v>0?'':'none';if(!(v>0))return;e.style.opacity=v;e.setAttribute('transform',`translate(530 ${455+Math.sin(t*1.1)*5}) scale(${1.95*(.82+.18*bk((t-a)/.7))})`);
  const u=t-T(+e.dataset.r),g=io(u/.35),h=Math.exp(-Math.pow((u-.4)/.28,2));e.querySelectorAll('.mr').forEach(q=>{q.style.opacity=.28+.72*g;q.style.transformBox='fill-box';q.style.transformOrigin='center';q.style.transform=`scale(${1+.045*h})`})});
 $$('.tk').forEach(e=>{e.style.opacity=fi(e)*fo(e)});
 $$('.mn').forEach(e=>{const s=bk((t-T(+e.dataset.a))/.5),on=win(t,+e.dataset.n,+e.dataset.z,.35),mv=io((t-T(1095.0))/.7),i=+e.dataset.i,y=800+175*mv,x=(960+(i-2.5)*235)*(1-mv)+(+e.dataset.x)*mv,sc=(.52*(1-mv)+.27*mv)*(1+.28*on*mv),v=t<T(+e.dataset.a)?0:1-io((t-T(1135.8))/.35);e.style.display=v>0?'':'none';e.style.opacity=v*(1-mv*.62*(1-on));e.setAttribute('transform',`translate(${x} ${y}) scale(${Math.max(sc*s,.001)})`)});
 $$('.mg').forEach(e=>{const s=bk((t-T(+e.dataset.a))/.6),v=fi(e)*(1-io((t-T(1141.3))/.35));e.style.display=v>0?'':'none';e.style.opacity=v;e.setAttribute('transform',`translate(${e.dataset.x} ${e.dataset.y}) scale(${Math.max(.72*s,.001)})`)});
 $$('.sb').forEach(e=>{const u=io((t-T(+e.dataset.a))/.7);e.setAttribute('stroke-dasharray',`${u} 2`);e.style.opacity=u>0?.8*(1-io((t-T(1141.3))/.3)):0});
 $$('.alat').forEach(e=>{const a=T(+e.dataset.a),v=cl((t-a)/.4)*(1-io((t-T(81.6))/.35));e.style.display=v>0?'':'none';e.style.opacity=v;e.setAttribute('transform',`translate(${e.dataset.x} ${510+Math.sin(t*1.2+e.dataset.x)*5}) scale(${.8+.2*bk((t-a)/.7)})`)});
 $$('.alir').forEach(e=>e.setAttribute('stroke-dashoffset',-t*70));$$('.lampu').forEach(e=>e.style.opacity=io((t-T(77.3))/.4)*(.8+.2*Math.sin(t*3)));
 const gx=x+cl((s-2.4)/2.6)*62+(960-x)*.45;$('#bgw').setAttribute('transform',`translate(${o>.5?gx:960} 520) scale(${1500*(1+.012*beat)} ${1010*(1+.012*beat)})`);
 $('#tutup').style.opacity=1-io(t/.5)*(1-io((t-DUR+.9)/.8));
}
window.render=render;render(0);
