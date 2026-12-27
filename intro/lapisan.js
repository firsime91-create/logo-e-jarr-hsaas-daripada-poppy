const{chromium}=require('playwright'),fs=require('fs');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:3840,height:2160}});
for(const f of fs.readdirSync('lapisan').filter(f=>f.endsWith('.svg'))){await p.setContent('<style>body{margin:0}svg{display:block;width:3840px;height:2160px}</style>'+fs.readFileSync('lapisan/'+f,'utf8'));await p.screenshot({path:'lapisan/'+f.replace('.svg','.png'),omitBackground:true})}
await b.close()})()
