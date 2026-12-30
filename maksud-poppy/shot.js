const {chromium}=require('playwright');const [,,mode,...r]=process.argv;
(async()=>{const br=await chromium.launch();const p=await br.newPage({viewport:{width:1920,height:1080}});p.on('pageerror',e=>console.log(String(e)));
await p.goto('file://'+__dirname+'/index.html');await p.evaluate(()=>document.fonts.ready);await p.evaluate(()=>render(20));await p.waitForTimeout(300);
if(mode=='t'){for(const t of r){await p.evaluate(t=>render(t),+t);await p.screenshot({path:`t/${(+t).toFixed(1).padStart(5,'0')}.jpg`,type:'jpeg',quality:85})}}
else{const F=Math.round(157.5*30);for(let i=+r[0];i<F;i+=+r[1]){await p.evaluate(t=>render(t),i/30);await p.screenshot({path:`f/${String(i).padStart(5,'0')}.jpg`,type:'jpeg',quality:96})}}
await br.close()})()
