/* Make just the stills without having to encode a movie. */
'use strict';
const fs=require('node:fs'),path=require('node:path');
const Camera=require('./movie.js'),{png}=require('./render.js');
const [input,folder]=process.argv.slice(2);
const doc=JSON.parse(fs.readFileSync(input,'utf8'));
const f=new Camera(doc);
for(let j=0;j<doc.stages.length;j++){
  const s=doc.stages[j],end=doc.stages[j+1]?.first??doc.strokes.length;
  for(let i=s.first;i<end;i++)f.e.stroke(doc.strokes[i]);
  f.develop(true);
  const filename=String(j+1).padStart(2,'0')+' - '+s.title+'.png';
  png(path.join(folder,filename),f.width,f.height,f.small,5);
  console.log(filename);
}
