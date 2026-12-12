// Use the real viewer at its starting date and angle for every preview.
const {chromium}=require('playwright-core')
const {pathToFileURL}=require('node:url')
const assert=require('node:assert/strict')
;(async()=>{
 const browser=await chromium.launch({
  executablePath:process.env.CHROME||'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
  headless:true,args:['--enable-unsafe-swiftshader','--enable-gpu','--use-angle=metal','--allow-file-access-from-files']
 })
 try{
  const p=await browser.newPage({viewport:{width:1440,height:940},deviceScaleFactor:2})
  const errors=[]
  p.on('pageerror',err=>errors.push(err.message))
  await p.goto(pathToFileURL(process.cwd()+'/Antikythera-offline.html').href)
  await p.waitForSelector('#space canvas')
  assert.equal(await p.getAttribute('#case','aria-pressed'),'false')
  assert.equal(await p.getAttribute('[data-v=front]','class'),'on')
  const capture=async options=>{
   await p.evaluate(()=>new Promise(done=>requestAnimationFrame(()=>requestAnimationFrame(()=>requestAnimationFrame(()=>done())))))
   await p.screenshot({scale:'css',...options})
  }
  await capture({path:'Preview.png'})
  // Hide the interface and move one zoom step closer for small social cards.
  await p.addStyleTag({content:'main{display:block}#space{position:fixed;inset:0;width:100vw;height:100vh}#space>*:not(canvas),header,aside,footer{display:none!important}'})
  await p.setViewportSize({width:1200,height:630})
  await p.locator('#zoomIn').evaluate(b=>b.click())
  await capture({path:'Social/front-2026.jpg',quality:95})
  await p.setViewportSize({width:256,height:256})
  await capture({path:'Social/dial-icon.png'})
  assert.deepEqual(errors,[])
 }finally{await browser.close()}
})()
