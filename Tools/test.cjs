const {chromium}=require('playwright-core')
;(async()=>{
const browser=await chromium.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless:true,args:['--enable-unsafe-swiftshader','--use-angle=metal','--enable-gpu','--allow-file-access-from-files']})
try{
const p=await browser.newPage({viewport:{width:1410,height:940}})
p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',e=>{if(e.type()==='error')console.log(e.text())})
await p.goto(require('url').pathToFileURL(process.cwd()+'/Antikythera.html').href)
await p.waitForSelector('#space canvas',{timeout:12000})
for(let v of ['train','front','rear','lunar','explode','all']){
 await p.click('[data-v='+v+']');if(v==='front')await p.click('#next')
 await p.waitForTimeout(300);await p.screenshot({path:'tmp/'+v+'.png'})
}
await p.click('#play');await p.waitForTimeout(650);await p.click('#play');console.log(await p.locator('#year').textContent())
await p.click('#evidence');console.log(await p.locator('#photo').evaluate(i=>[i.naturalWidth,i.naturalHeight]));await p.click('#close')
await p.selectOption('#ring','365');await p.click('#zero');console.log(await p.locator('#card').innerText())
}finally{await browser.close()}
})()
