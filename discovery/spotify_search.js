const { chromium } = require('playwright'); const fs=require('fs');
const qs=JSON.parse(fs.readFileSync(process.argv[2]));
(async()=>{
 const b=await chromium.launch(); const p=await (await b.newContext({locale:'en-US'})).newPage(); const out={};
 for(const q of qs){
  try{ await p.goto('https://open.spotify.com/search/'+encodeURIComponent(q)+'/playlists',{waitUntil:'domcontentloaded'}); await p.waitForTimeout(5000);
   const cards=await p.$$eval('a[href*="/playlist/"]',els=>els.slice(0,8).map(e=>{const c=e.closest('[data-encore-id="card"]')||e.parentElement.parentElement;return {href:e.getAttribute('href'),title:e.textContent,sub:(c.innerText||'').split('\n').slice(-1)[0]}}));
   for(const c of cards.slice(0,4)){ try{await p.goto('https://open.spotify.com'+c.href,{waitUntil:'domcontentloaded'});await p.waitForTimeout(2500);const t=await p.locator('main').innerText();const m=t.match(/([\d,\.]+)\s+saves?/i);c.saves=m?m[1]:null;}catch(e){} }
   out[q]=cards;
  }catch(e){out[q]='ERR'}
  console.log('##',q); for(const c of (out[q]||[])) console.log('   ',(c.title||'').slice(0,60),'|',(c.sub||'').slice(0,30),'|',c.saves);
 }
 fs.writeFileSync(process.argv[3],JSON.stringify(out,null,1)); await b.close();
})();
