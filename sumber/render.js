// SVG -> PNG untuk semua logo
const{chromium}=require('playwright'),fs=require('fs');(async()=>{const O='../logo/',b=await chromium.launch();
for(const f of fs.readdirSync(O).filter(f=>f.endsWith('.svg')&&(!process.argv[2]||f.startsWith(process.argv[2])))){const s=fs.readFileSync(O+f,'utf8'),[,w,h]=s.match(/viewBox="\d+ \d+ (\d+) (\d+)"/).map(Number);
const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:w<1000?4:2});await p.setContent('<style>body{margin:0}svg{display:block;width:100vw}</style>'+s);await p.screenshot({path:O+f.replace('.svg','.png'),omitBackground:true});await p.close()}
await b.close()})()
