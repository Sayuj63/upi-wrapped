import { chromium } from 'playwright';
import { mkdir } from 'node:fs/promises';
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
} finally { await browser.close(); }
