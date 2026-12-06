import { chromium } from 'playwright';
import { mkdir, readFile } from 'node:fs/promises';
import { pathToFileURL } from 'node:url';
import { resolve } from 'node:path';
await mkdir('docs/screenshots',{recursive:true});
const browser=await chromium.launch({headless:true});
try {
 const url=pathToFileURL(resolve('demo/index.html')).href;
 const page=await browser.newPage({viewport:{width:1280,height:800}, reducedMotion:'reduce',deviceScaleFactor:1});
 await page.goto(url);
 if(!(await page.locator('.stamp').textContent()).includes('SYNTHETIC DEMO')) throw new Error('Refusing to capture non-demo data');
 for(const [chapter,name] of [[1,'cover'],[4,'monthly'],[7,'people'],[17,'explorer']]){
   await page.getByRole('button',{name:'Chapter '+chapter,exact:true}).click();
   await page.screenshot({path:'docs/screenshots/'+name+'.png',animations:'disabled'});
 }
 const mobile=await browser.newPage({viewport:{width:390,height:844},deviceScaleFactor:1,isMobile:true,hasTouch:true,reducedMotion:'reduce'});
 await mobile.goto(url);
 await mobile.screenshot({path:'docs/screenshots/mobile.png',animations:'disabled'});
 // Create a product banner using the actual captures (not AI mockups).
 const uri=async (path,mime)=>'data:'+mime+';base64,'+(await readFile(path)).toString('base64');
 const logo=await uri('docs/brand/logo.webp','image/webp');
 const cover=await uri('docs/screenshots/cover.png','image/png');
 const monthly=await uri('docs/screenshots/monthly.png','image/png');
 const people=await uri('docs/screenshots/people.png','image/png');
 const hero=await browser.newPage({viewport:{width:1440,height:810},deviceScaleFactor:1});
 await hero.setContent(`<!doctype html><html><head><style>
 *{box-sizing:border-box}body{margin:0;background:#151024;color:#fff;font-family:Arial,Helvetica,sans-serif}.hero{height:810px;padding:66px 58px;position:relative;overflow:hidden;background:radial-gradient(ellipse at 80% 22%,#59319d 0,transparent 40%),radial-gradient(ellipse at 12% 95%,#4b1a6b 0,transparent 46%),#151024}.ring{position:absolute;border:2px solid #ab80fa44;border-radius:50%;width:580px;height:580px;right:-190px;top:-270px;box-shadow:0 0 0 28px #ab80fa22,0 0 0 56px #ab80fa11}.copy{position:relative;z-index:2;width:620px}.logo{width:260px;border-radius:12px;margin-bottom:44px}.kicker{font-size:17px;letter-spacing:4px;font-weight:bold;color:#c9bbff;margin-bottom:20px}.headline{font-size:86px;letter-spacing:-5px;line-height:.94;font-weight:900;margin:0 0 24px}.accent{color:#dfff52}.description{font-size:24px;line-height:1.4;color:#e9e1f8;width:515px}.pills{display:flex;gap:9px;margin-top:30px}.pill{font-size:15px;padding:12px 15px;border:1px solid #9b86c8;border-radius:100px;color:#e9e1f8;font-weight:bold}.screen{position:absolute;width:630px;border:3px solid #e4d7ff;border-radius:19px;box-shadow:0 20px 64px #0009;object-fit:contain}.s1{top:48px;right:44px;transform:rotate(5deg)}.s2{top:273px;right:152px;transform:rotate(-5deg);border-color:#ffb45e}.s3{top:454px;right:33px;transform:rotate(3deg);border-color:#dfff52}.footer{position:absolute;bottom:30px;left:60px;font-size:13px;letter-spacing:2px;color:#b5a5cf;font-weight:bold}
 </style></head><body><main class="hero"><div class="ring"></div><div class="copy"><img class="logo" src="${logo}"><div class="kicker">THE UPI GENERATION / 2026</div><h1 class="headline">Money.<br>In <span class="accent">motion.</span></h1><div class="description">Turn your Google Pay statement into an animated, personal money story.</div><div class="pills"><span class="pill">18 chapters</span><span class="pill">Offline HTML</span><span class="pill">Agent Skill</span></div></div><img class="screen s1" src="${cover}"><img class="screen s2" src="${monthly}"><img class="screen s3" src="${people}"><div class="footer">ACTUAL PRODUCT SCREENS · FICTIONAL DEMO DATA</div></main></body></html>`);
 await hero.screenshot({path:'docs/screenshots/hero.png',animations:'disabled'});
} finally { await browser.close(); }
