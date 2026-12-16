/* Node runner. PNG is written directly from the easel with lossless DEFLATE. */
'use strict';
const fs=require('node:fs'), zlib=require('node:zlib'), path=require('node:path');
const Easel=require('./brush.js');
function integer(x){let b=Buffer.alloc(4);b.writeUInt32BE(x);return b}
function chunk(type, data) {
  const payload=Buffer.concat([Buffer.from(type),data]);
  return Buffer.concat([integer(data.length),payload,integer(zlib.crc32(payload))]);
}
function png(file,w,h,rgba,level=4){
  const scan=Buffer.alloc((1+w*3)*h);
  for(let j=0,k=0,i=0;j<h;j++){
    scan[k++]=1; // PNG Sub
    let r=0,g=0,b=0;
    for(let x=0;x<w;x++){
      scan[k++]=rgba[i]-r;scan[k++]=rgba[i+1]-g;scan[k++]=rgba[i+2]-b;
      r=rgba[i];g=rgba[i+1];b=rgba[i+2];i+=4;
    }
  }
  const ihdr=Buffer.concat([integer(w),integer(h),Buffer.from([8,2,0,0,0])]);
  const ppi=Buffer.concat([integer(11811),integer(11811),Buffer.from([1])]);
  const out=Buffer.concat([Buffer.from([137,80,78,71,13,10,26,10]),chunk('IHDR',ihdr),
    chunk('sRGB',Buffer.from([0])),chunk('pHYs',ppi),chunk('IDAT',zlib.deflateSync(scan,{level})),chunk('IEND',Buffer.alloc(0))]);
  fs.mkdirSync(path.dirname(file),{recursive:true});
  fs.writeFileSync(file,out);
}
function render(){
  const [input,output,size,stageDir,stop,level,logFile]=process.argv.slice(2);
  const doc=JSON.parse(fs.readFileSync(input,'utf8'));
  const then=performance.now();
  // Only retain brush loads that change the master canvas. A dry bristle
  // or a path past an edge can miss every sample. Omitting such a load
  // also leaves every subsequent mixture on this canvas unchanged.
  const kept=[], sections=[], pixels=[];
  const e=new Easel(+size,doc), A=new Uint8ClampedArray(4*e.height*e.width);
  function picture(file,compression=1){
    e.expose(A);
    png(file,e.width,e.height,A,+compression);
  }
  console.log('Prepared canvas',e.width,e.height,'in',((performance.now()-then)/1000).toFixed(2),'s');
  const limit=+stop?Math.min(+stop,doc.strokes.length):doc.strokes.length;
  let start=performance.now(), j=0;
  for(let i=0;i<limit;i++){
    if(logFile && i===doc.stages[j].first)sections.push({...doc.stages[j],first:kept.length});
    const count=e.stroke(doc.strokes[i]);
    if(logFile && count){kept.push(doc.strokes[i]);pixels.push(count)}
    while(j<doc.stages.length && i+1===(doc.stages[j+1]?.first??doc.strokes.length)){
      const title=doc.stages[j].title;
      console.log(String(j+1).padStart(2,'0'),title,'|',logFile?kept.length:i+1,'strokes |',((performance.now()-start)/1000).toFixed(2),'s');
      j++;
      if(stageDir && stageDir!=='-')picture(path.join(stageDir,String(j).padStart(2,'0')+' - '+title+'.png'),level??4);
      start=performance.now();
    }
  }
  if(output!=='-')picture(output,level??3);
  if(logFile){
    const journal={...doc,strokes:kept,stages:sections};
    fs.writeFileSync(logFile,JSON.stringify(journal));
    console.log('Marks on canvas',kept.length,'of',limit,'motions. Total pixel deposits',pixels.reduce((a,b)=>a+b,0));
  }
  console.log('Finished',logFile?kept.length:limit,'strokes in',((performance.now()-then)/1000).toFixed(2),'s');
}
if(require.main===module) render();
module.exports={png,integer,chunk};
