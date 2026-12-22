import cc from '@sparticuz/chromium';
import { createRequire } from 'node:module';
import { readFile,writeFile,mkdir,rename,stat } from 'node:fs/promises';
import path from 'node:path';
import { pathToFileURL } from 'node:url';
import { createHash } from 'node:crypto';
const require=createRequire(import.meta.url);
const {chromium}=require('playwright');
const [folderArg,outArg,...requested]=process.argv.slice(2);
if(!folderArg||!outArg)throw new Error('Usage: render_chunks.mjs <HTML directory> <PDF directory> [chunks...]');
const folder=path.resolve(folderArg),output=path.resolve(outArg);await mkdir(output,{recursive:true});
const index=JSON.parse(await readFile(path.join(folder,'structure.json'),'utf8'));
const groups=requested.length?requested:index.groups;
const hash=b=>createHash('sha256').update(b).digest('hex');
const browser=await chromium.launch({executablePath:await cc.executablePath(),headless:true,args:cc.args});
try {for(const group of groups){
 const file=path.join(folder,group+'.html'),dest=path.join(output,group+'.pdf'),record=dest+'.json';
 const sourceHash=hash(await readFile(file));
 try {
  const prior=JSON.parse(await readFile(record,'utf8'));
  if(prior.html_sha256===sourceHash&&prior.pdf_sha256===hash(await readFile(dest))){
   // The HTML uses content-addressed image names. The converter verifies and
   // rewrites their bytes from the current ODT. An identical HTML hash and
   // verified PDF hash therefore identify the same rendered section, even if
   // a caption in another section changes the overall ODT archive hash.
   if(prior.odt_sha256!==index.odt_sha256){prior.odt_sha256=index.odt_sha256;await writeFile(record,JSON.stringify(prior,null,2));}
   console.log('Verified cached',group);continue;
  }
 }catch{}
 const page=await browser.newPage();
 try {await page.goto(pathToFileURL(file).href,{waitUntil:'load',timeout:120000});
 const failures=await page.evaluate(async()=>{await document.fonts.ready;const ims=Array.from(document.images);await Promise.all(ims.map(im=>im.decode().catch(()=>{})));return ims.filter(x=>!x.complete||!x.naturalWidth).map(x=>x.src);});
 if(failures.length)throw new Error('Failed local images: '+failures.join(','));
 const tmp=dest+'.partial';await page.pdf({path:tmp,preferCSSPageSize:true,printBackground:true,outline:false,tagged:false,timeout:180000});
 await rename(tmp,dest);const b=await readFile(dest);if(b.length<1000||!b.toString('ascii',0,5).startsWith('%PDF-'))throw new Error('invalid PDF '+dest);
 await writeFile(record,JSON.stringify({group,html_sha256:sourceHash,odt_sha256:index.odt_sha256,pdf_sha256:hash(b),bytes:b.length},null,2));console.log('Rendered',group,b.length,'bytes');
 }finally{await page.close();}
 }}finally{await browser.close();}
