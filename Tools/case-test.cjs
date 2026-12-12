// Run from the repository root after rebuilding both viewers.
const {chromium}=require('playwright-core')
const assert=require('node:assert/strict')
const {pathToFileURL}=require('node:url')
const fs=require('node:fs')
;(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROME||'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless:true,args:['--enable-unsafe-swiftshader','--use-angle=swiftshader','--allow-file-access-from-files']})
 try{
  fs.mkdirSync('tmp',{recursive:true})
  const errors=[]
  for(const directory of ['','Variant228/']){
   const p=await browser.newPage({viewport:{width:1440,height:960}})
   p.on('pageerror',e=>{console.log(e.message);errors.push(e.message)})
   const home=process.env.SITE||pathToFileURL(process.cwd()+'/').href
   await p.goto(home+directory+'Antikythera.html#case')
   await p.waitForSelector('#case[aria-pressed=true]',{timeout:20000})
   const click=id=>p.locator('#'+id).click()
   const shot=async name=>{
    if(directory)return
    await p.waitForTimeout(240)
    await p.screenshot({path:'tmp/case-'+name+'.png'})
   }
   await shot('front')
   await click('next')
   const year=await p.innerText('#year')
   assert.notEqual(year,'0.000 y')
   await p.selectOption('#covers','beside')
   await shot('beside')
   await p.click('[data-v=rear]')
   await shot('rear')
   await click('read')
   assert.equal(await p.locator('#inscriptions section').count(),5)
   assert.equal(await p.locator('#inscriptions h2').nth(1).innerText(),'Back cover')
   await shot('reader')
   await click('closeRead')
   await p.selectOption('#covers','closed')
   await shot('shut')
   await p.click('[data-v=front]')
   await shot('closed')
   await click('case')
   assert.equal(await p.getAttribute('#case','aria-pressed'),'false')
   assert.equal(await p.innerText('#year'),year)
   assert.equal(await p.getAttribute('[data-v=train]','class'),'on')
   for(const [index,expected] of [[5,'Machaneus II (proposed)'],[129,'Machaneus II (attested)'],[235,'Apellaios']]){
    await p.locator('#time').evaluate((input,i)=>{
     input.value=String((i-.5)*19/235);input.dispatchEvent(new Event('input'))
    },index)
    assert.ok((await p.innerText('#month')).includes(expected))
   }
   await click('zero')
   await p.click('[data-v=lunar]')
   await click('case')
   await click('case')
   assert.equal(await p.getAttribute('[data-v=lunar]','class'),'on')
   await click('case')
   await p.selectOption('#covers','open')
   await p.setViewportSize({width:390,height:844})
   await shot('mobile')
   for(const width of [320,390,1024,1280,1440]){
    await p.setViewportSize({width,height:844})
    assert.equal(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),true,'Overflow '+width)
   }
   await p.click('[data-v=explode]')
   assert.equal(await p.getAttribute('#case','aria-pressed'),'false')
   const files=await p.locator('a[href$=".pdf"]').evaluateAll(links=>links.map(a=>a.href))
   assert.equal(files.length,4)
   for(const file of files)if(file.startsWith('file:'))assert.ok(fs.existsSync(new URL(file)),file)
   console.log(directory||'229T','passed',year,files.length,'PDFs')
   await p.close()
  }
  assert.deepEqual(errors,[])
 }finally{await browser.close()}
})()
