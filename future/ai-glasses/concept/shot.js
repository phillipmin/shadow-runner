const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader','--allow-file-access-from-files']});
 for(const v of ['ar','hud']){const p=await b.newPage({viewport:{width:2400,height:1350}});p.on('pageerror',e=>console.log('ERR',e.message));
  await p.goto('file://'+__dirname+'/scene.html?v='+v);await p.waitForFunction(()=>document.title==='ready',null,{timeout:20000});await p.waitForTimeout(500);
  await p.screenshot({path:'glass_'+v+'.png'});await p.close()}
 await b.close()})();
