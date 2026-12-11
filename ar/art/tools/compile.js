const {chromium}=require('playwright');const fs=require('fs');const [out,...imgs]=process.argv.slice(2);
(async()=>{const b=await chromium.launch();const p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('http://localhost:8765/ar/art/tools/compile.html');await p.waitForFunction('window.ready');
const s=await p.evaluate(l=>go(l),imgs);fs.writeFileSync(out,Buffer.from(s,'base64'));console.log('ok',fs.statSync(out).size);await b.close()})();
