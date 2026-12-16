/* Film both editions directly at the easel. Each brush motion is replayed on
   the same 8,000-pixel ground used for the print. The camera resolves a
   4 x 4 neighbourhood per pixel. Only the area touched needs developing.
   No input files other than the brush journal. */
'use strict';
const {spawn,spawnSync}=require('node:child_process');
const {once}=require('node:events');
const fs=require('node:fs'),path=require('node:path');
const {createHash}=require('node:crypto');
const Easel=require('./brush.js');
const {png}=require('./render.js');
class Camera {
  constructor(doc) {
    this.e=new Easel(8000,doc);
    this.width=2000; this.height=1500;
    this.full=new Uint8ClampedArray(this.e.width*this.e.height*4);
    this.small=new Uint8ClampedArray(this.width*this.height*4);
    this.yuv=Buffer.alloc(this.width*this.height*1.5);
  }
  develop(force=false) {
    const e=this.e,W=this.width,H=this.height,wh=W*H;
    if(!force && e.xMax<=e.xMin)return;
    // Allow one extra master pixel for the raking light calculation.
    // Then align to pairs of pixels in the movie for chroma subsampling.
    const l=force?0:Math.max(0,Math.floor((e.xMin-1)/8)*2);
    const t=force?0:Math.max(0,Math.floor((e.yMin-1)/8)*2);
    const r=force?W:Math.min(W,Math.ceil((e.xMax+1)/8)*2);
    const b=force?H:Math.min(H,Math.ceil((e.yMax+1)/8)*2);
    e.expose(this.full,e.width,l*4,t*4,(r-l)*4,(b-t)*4);
    const buf=this.full,p=this.small,out=this.yuv;
    for(let y=t;y<b;y++){
      for(let x=l,at=(y*W+l)*4;x<r;x++,at+=4){
        let rr=8,gg=8,bb=8;
        for(let k=0,o=(y*e.width+x)*16;k<4;k++,o+=e.width*4) {
          rr+=buf[o]+buf[o+4]+buf[o+8]+buf[o+12];
          gg+=buf[o+1]+buf[o+5]+buf[o+9]+buf[o+13];
          bb+=buf[o+2]+buf[o+6]+buf[o+10]+buf[o+14];
        }
        p[at]=rr>>4;p[at+1]=gg>>4;p[at+2]=bb>>4;p[at+3]=255;
      }
    }
    // BT.709 video range and 4:2:0 chroma.
    for(let y=t;y<b;y+=2){
      let i=y*W+l,j=wh+((y*W)>>2)+(l>>1);
      for(let x=l;x<r;x+=2,i+=2,j++){
        const m=4*i,n=4*(i+W);
        const R=p[m]+p[m+4]+p[n]+p[n+4],G=p[m+1]+p[m+5]+p[n+1]+p[n+5],B=p[m+2]+p[m+6]+p[n+2]+p[n+6];
        out[i]=16.5+.182586*p[m]+.614231*p[m+1]+.062007*p[m+2];
        out[i+1]=16.5+.182586*p[m+4]+.614231*p[m+5]+.062007*p[m+6];
        out[i+W]=16.5+.182586*p[n]+.614231*p[n+1]+.062007*p[n+2];
        out[i+W+1]=16.5+.182586*p[n+4]+.614231*p[n+5]+.062007*p[n+6];
        out[j]=128.5+(-.100644*R-.338572*G+.439216*B)*.25;
        out[j+(wh>>2)]=128.5+(.439216*R-.398942*G-.040274*B)*.25;
      }
    }
  }
}
const seconds=[5,6,8,3,6,6,4,5,5,7,6,4,4,4,6,5,4,3,7,5,4,4,3,5,3];
class Reel {
  constructor(folder,doc,every) {
    const title=every?'Every-Stroke':'Short-Film';
    this.file=path.join(folder,title+'.mp4');
    this.fps=every?60:30;this.count=0;this.every=every;this.chapters=[];
    this.started=Date.now();
    const fps=this.fps;
    let start=fps;
    this.cuts=doc.stages.map((s,i)=>{
      const end=doc.stages[i+1]?.first??doc.strokes.length;
      const length=end-s.first;
      const frames=every?length:Math.min(length,Math.round(fps*seconds[i]));
      const entry={title:s.title,firstFrame:start,firstStroke:s.first+1,frames,end};
      start+=frames;
      return entry;
    });
    this.total=start+4*fps;
    const meta=this.file+'.chapters';
    const sections=this.cuts.map((c,i)=>[
      '[CHAPTER]','TIMEBASE=1/'+fps,'START='+(i?c.firstFrame:0),
      'END='+(this.cuts[i+1]?.firstFrame??this.total),
      'title='+String(i+1).padStart(2,'0')+'   '+c.title].join('\n'));
    fs.writeFileSync(meta,';FFMETADATA1\n'+sections.join('\n')+'\n');
    const v=spawn('ffmpeg',['-v','error','-y','-f','rawvideo','-pixel_format','yuv420p','-video_size','2000x1500',
      '-framerate',String(fps),'-i','pipe:0','-f','ffmetadata','-i',meta,'-map','0:v:0','-map_chapters','1',
      '-an','-c:v','libx264','-preset','veryfast','-crf',every?'9':'12','-bf','0','-refs','1','-g',String(fps*5),
      '-threads',every?'6':'3','-x264-params','scenecut=0:rc-lookahead=10','-pix_fmt','yuv420p',
      '-color_primaries','bt709','-colorspace','bt709','-color_trc','bt709','-color_range','tv',
      '-metadata','title=The Last Crossing  /  '+(every?'Every stroke':'Short film'),
      '-metadata','comment='+(every?'One stroke per frame between opening and closing holds.':'All strokes applied in order, grouped by stage.'),
      '-movflags','+faststart',this.file],{stdio:['pipe','inherit','inherit']});
    this.error=null;
    this.stream=v.stdin;
    this.stream.on('error',e=>{this.error=e});
    this.ended=once(v,'close');
  }
  async send(yuv) {
    if(this.error)throw this.error;
    this.count++;
    await new Promise((resolve,reject)=>this.stream.write(yuv,err=>err?reject(err):resolve()));
  }
  async finish(strokes) {
    if(this.count!==this.total)throw Error('Frame count differs from schedule');
    this.stream.end();
    const [status]=await this.ended;
    if(status!==0)throw Error('FFmpeg exited with status '+status);
    fs.writeFileSync(this.file+'.json',JSON.stringify({width:2000,height:1500,fps:this.fps,openingFrames:this.fps,
      closingFrames:4*this.fps,strokeCount:strokes,frameCount:this.count,chapters:this.cuts},null,2));
    console.log(path.basename(this.file),this.count,'frames',this.fps,'fps');
    fs.unlinkSync(this.file+'.chapters');
  }
}
async function film(){
  const [input,folder,mode='both',stageDir]=process.argv.slice(2);
  if(!['both','every','short'].includes(mode))throw Error('Choose both, every or short');
  if(spawnSync('ffmpeg',['-version']).status!==0)throw Error('Install FFmpeg with libx264');
  fs.mkdirSync(folder,{recursive:true});
  const doc=JSON.parse(fs.readFileSync(input,'utf8'));
  const then=Date.now(), f=new Camera(doc);
  const reels=[true,false].filter(e=>mode==='both'||(e?'every':'short')===mode).map(e=>new Reel(folder,doc,e));
  f.develop(true);
  for(const v of reels)for(let j=0;j<v.fps;j++)await v.send(f.yuv);
  for(let j=0;j<doc.stages.length;j++){
    const start=doc.stages[j].first,end=doc.stages[j+1]?.first??doc.strokes.length;
    for(let i=start;i<end;i++){
      const touched=f.e.stroke(doc.strokes[i]);
      if(!touched)throw Error('No paint on master for stroke '+(i+1));
      let fresh=false;
      for(const v of reels){
        const c=v.cuts[j],next=v.count-c.firstFrame+1;
        if(next<=c.frames && (i+1-start)===Math.ceil(next*(end-start)/c.frames)){
          if(!fresh){f.develop();fresh=true}
          await v.send(f.yuv);
        }
      }
    }
    const copy=Buffer.from(f.yuv);
    f.develop(true);
    if(!copy.equals(f.yuv))throw Error('Incremental frame differs from full canvas');
    if(stageDir)png(path.join(stageDir,String(j+1).padStart(2,'0')+' - '+doc.stages[j].title+'.png'),f.width,f.height,f.small,5);
    console.log(j+1,doc.stages[j].title,end,'strokes, verified at',((Date.now()-then)/1000).toFixed(1),'s');
  }
  for(const v of reels)for(let j=0;j<v.fps*4;j++)await v.send(f.yuv);
  for(const v of reels)await v.finish(doc.strokes.length);
  console.log('Master RGBA SHA256',createHash('sha256').update(f.full).digest('hex'));
  console.log('Done in',(Date.now()-then)/1000,'s');
}
if(require.main===module)film().catch(e=>{console.error(e);process.exitCode=1});
module.exports=Camera;
