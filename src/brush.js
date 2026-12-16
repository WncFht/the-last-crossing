/* The material layer. Shared by the print, stage and timelapse renderers.
   All lengths and bristle spacings are in studio coordinates (1600 x 1200).
   A stroke is a centre line, a diameter at each vertex and two loads of paint.
   Each stroke is deposited exactly once, even where the footprint folds over. */
'use strict';
const INKS = [
 // edge, dry gaps, ridge, streaks, hair spacing, body, carried paint, heel hardness
 [ .45, .02, .05, .22, 3.90, .10, .16, .45 ],  // 0 wash
 [ .14, .10, .45, .56, 2.15, .59, .10, .24 ],  // 1 filbert
 [ .09, .13, .66, .82, 1.60, .76, .05, .11 ],  // 2 bright
 [ .22, .58, .34, .98, 1.72, .28, .015,.17 ],  // 3 scumble
 [ .12, .055,.37, .38, 1.08, .46, .06, .70 ],  // 4 rigger
 [ .06, .12, .98, .67, 1.29, 1.0, .015,.09 ],  // 5 loaded knife
 [ .76, .00, .00, .09, 6.00, .01, .20, 1.0 ],  // 6 mop
 [ .11, .24, .42, 1.06, 2.45, .52, .025,.19 ],  // 7 split flat
 [ .20, .32, .71, .93,  .92, .80, .02, .34 ],  // 8 hog
];
function clamp01(x) {return x<=0?0:x>=1?1:x}
function smooth(v) {return v*v*(3-2*v)}
function scramble(a) {
  a = Math.imul(a ^ (a >>> 16), 0x7feb352d);
  a = Math.imul(a ^ (a >>> 15), 0x846ca68b);
  return (a ^ (a >>> 16)) >>> 0;
}
function lattice(x,y,k) {
  return scramble(Math.imul(x,0x26e35b3b)+Math.imul(y,0x4b5d1241)+k) * 2.3283064365386963e-10;
}
function noise2(x,y,k) {
  const i=Math.floor(x),j=Math.floor(y),u=smooth(x-i),v=smooth(y-j);
  return (lattice(i,j,k)*(1-u)+lattice(i+1,j,k)*u)*(1-v)
        +(lattice(i,j+1,k)*(1-u)+lattice(i+1,j+1,k)*u)*v;
}
function ramp(a,t) {
  const u=t|0;
  return a[u]+(a[u+1]-a[u])*(t-u);
}
// Paint trapped in the grooves of a loose linen ground. The warp wanders a little.
// Render the same spatial frequencies at each resolution, filtering fine ones out.
function linen(width,height,scale) {
  const fabric=new Int8Array(width*height), dx=1/scale;
  const fine=clamp01((scale-.77)*.49);
  const warp = new Float32Array(width),weft=new Float32Array(height);
  for(let i=0;i<width;i++) warp[i]=noise2(i*dx*.13,1,63)*2.1+noise2(i*dx*.022,1,4)*5;
  for(let j=0;j<height;j++) weft[j]=noise2(1,j*dx*.11,27)*2.25+noise2(1,j*dx*.02,6)*4;
  for(let j=0,i=0;j<height;j++){
    const y=(j+.5)*dx, wy=weft[j];
    for(let k=0;k<width;k++,i++){
      const x=(k+.5)*dx;
      const seed = lattice(k,j,1541)-.5;
      const n=noise2(x*.78,y*.78,321)-.5, n2=noise2(x*.18,y*.18,555)-.5;
      const yThread=y*5.6+warp[k]+.6*n2+.38*seed;
      const xThread=x*5.11+wy+.75*n+.52*seed;
      const thread=Math.sin(xThread)+Math.cos(yThread)+.65*Math.sin(.5*xThread)*Math.sin(.5*yThread);
      fabric[i]=Math.max(-126,Math.min(126,seed*(48+fine*29)+n*58+n2*43+fine*thread*19));
    }
  }
  return fabric;
}
class Easel {
  constructor(width, journal) {
    this.scale=width/journal.size[0]; this.width=width;
    this.height=Math.round(journal.size[1]*this.scale);
    this.ground=journal.ground;
    const n=width*this.height;
    this.paper=linen(width,this.height,this.scale);
    this.paint=new Uint8ClampedArray(n*4);
    this.relief=new Uint8Array(n);
    this.reset();
    this.allocate(10000);
    this.fibres = new Float32Array(4096);
    this.tufts = new Float32Array(4096);
    this.wobble = new Float32Array(4096);
    this.flow = new Float32Array(4096);
  }
  allocate(n){
    this.capacity=n;
    this.depth=new Float32Array(n);
    this.u=new Float32Array(n); this.v=new Float32Array(n);
    this.radius=new Float32Array(n);
    this.indexes=new Int32Array(n);
  }
  reset(){
    const p=this.paint, c=this.ground, r=c>>16,g=(c>>8)&255,b=c&255;
    for(let i=0,j=0;i<p.length;i+=4,j++){
      const grain=this.paper[j]*.115;
      p[i]=r+grain;p[i+1]=g+grain;p[i+2]=b+grain;p[i+3]=255;
    }
    this.relief.fill(0);
    this.clearDirty();this.dirty(0,0,this.width,this.height);
  }
  clearDirty(){this.xMin=this.width;this.yMin=this.height;this.xMax=this.yMax=0}
  dirty(l,t,r,b){
    this.xMin=Math.min(this.xMin,l);this.xMax=Math.max(this.xMax,r);
    this.yMin=Math.min(this.yMin,t);this.yMax=Math.max(this.yMax,b);
  }
  save(){return [this.paint.slice(),this.relief.slice()]}
  restore(state){
    this.paint.set(state[0]);this.relief.set(state[1]);
    this.dirty(0,0,this.width,this.height);
  }
  // Rasterise a chain of tapered segments into a local s,t coordinate system.
  // Keep the point closest to the centre of the moving bundle of bristles.
  stroke(record) {
    const mode=record[0], color=record[1], to=record[2], opa=record[3], seed=record[4],
          knots=record[5], brush=INKS[mode], wet=record[6]===undefined?brush[6]:record[6];
    const S=this.scale, W=this.width, H=this.height, end=knots.length-3;
    let x0=W,y0=H,x1=0,y1=0, maxR=0, pathLen=0;
    for(let k=0;k<=end;k+=3){
      const x=knots[k]*S,y=knots[k+1]*S,r=knots[k+2]*.5*S;
      x0=Math.min(x0,x-r-1);y0=Math.min(y0,y-r-1);
      x1=Math.max(x1,x+r+1);y1=Math.max(y1,y+r+1);
      maxR=Math.max(r,maxR);
      if(k>0) pathLen+=Math.hypot(x-knots[k-3]*S,y-knots[k-2]*S);
    }
    x0=Math.max(0,Math.floor(x0));y0=Math.max(0,Math.floor(y0));
    x1=Math.min(W,Math.ceil(x1));y1=Math.min(H,Math.ceil(y1));
    const bw=x1-x0, bh=y1-y0;
    if(bw<=0 || bh<=0 || pathLen<.0001) return;
    this.dirty(x0,y0,x1,y1);
    if(bw*bh>this.capacity) this.allocate(Math.ceil(bw*bh*1.16));
    const depth=this.depth,uu=this.u,vv=this.v,radius=this.radius, idx=this.indexes;
    const realWidth=maxR*2/S,len=pathLen/S;
    const n=Math.min(1930,Math.max(2,realWidth/brush[4]));
    const nLong=Math.min(4010,3+len/(3+realWidth*.39));
    const h=this.fibres,t=this.tufts, wob=this.wobble,flow=this.flow;
    let rand=seed|0;
    for(let i=0;i<n*2+42;i++){
      rand=Math.imul(rand,1664525)+1013904223|0;
      h[i]=rand/2147483648;
      rand=Math.imul(rand,1664525)+1013904223|0;
      t[i]=rand/2147483648;
    }
    for(let i=0;i<nLong+5;i++){
      rand=Math.imul(rand,1664525)+1013904223|0;wob[i]=rand/2147483648;
      rand=Math.imul(rand,1664525)+1013904223|0;flow[i]=rand/2147483648;
    }
    let total=0,start=0;
    const round=brush[7];
    const slant=(lattice(seed,2,701)-.5)*.69*(1-round);
    for(let k=0;k<end;k+=3){
      const ax=knots[k]*S,ay=knots[k+1]*S,bx=knots[k+3]*S,by=knots[k+4]*S;
      const ra=knots[k+2]*S*.5,rb=knots[k+5]*S*.5;
      const L=Math.hypot(bx-ax,by-ay);
      if(L<.00001) continue;
      const tx=(bx-ax)/L, ty=(by-ay)/L, dr=(rb-ra)/L;
      const R=Math.max(ra,rb)+.88;
      const left=Math.max(x0,Math.floor(Math.min(ax,bx)-R)),right=Math.min(x1,Math.ceil(Math.max(ax,bx)+R));
      const top=Math.max(y0,Math.floor(Math.min(ay,by)-R)),bot=Math.min(y1,Math.ceil(Math.max(ay,by)+R));
      // Rows are clipped to a narrow strip even for a long diagonal hairline.
      const clip=Math.abs(ty)>.025, invTy=clip?1/ty:0, spread=R*Math.abs(invTy)+1;
      for(let y=top;y<bot;y++){
        const py=y+.5-ay,xc=ax+py*tx*invTy;
        const l=clip?Math.max(left,Math.floor(xc-spread)):left,
              r=clip?Math.min(right,Math.ceil(xc+spread)):right;
        let q=(y-y0)*bw+l-x0;
        for(let x=l;x<r;x++,q++){
          const px=x+.5-ax, along=px*tx+py*ty, cross=py*tx-px*ty;
          const a=along<0?0:along>L?L:along;
          let out=along-a;
          // The cut of a wide brush has a bias, and individual fibres
          // overhang it in clumps. Both ends leave a broken, skewed edge.
          if((k===0 && along<ra*.5)||(k===end-3 && L-along<rb*.5)){
            const i=9+.5*n*(1+Math.min(1,Math.max(-1,cross/Math.max(.5,ra+dr*a))));
            const cut=(ramp(t,2+i*.23)*.15+ramp(h,i)*.115+ramp(t,i*1.89)*.07)*(1-round);
            if(k===0 && along<ra*.5) out=Math.min(0,along+cross*slant+cut*ra)/round;
            if(k===end-3 && L-along<rb*.5 && (k!==0||along>L*.5)) out=Math.max(0,along-L+cross*slant+cut*rb)/round;
          }
          const realR=ra+dr*a, rr=Math.max(.46,realR)+.54;
          const distance2=(out*out+cross*cross)/(rr*rr);
          if(distance2>=1)continue;
          const score=1-distance2;
          if(score<=depth[q]) continue;
          if(depth[q]===0)idx[total++]=q;
          depth[q]=score;uu[q]=cross/rr;vv[q]=(start+a)/pathLen;radius[q]=realR;
        }
      }
      start+=L;
    }
    const soft=brush[0],dry=brush[1],ridge=brush[2],streak=brush[3];
    const paint=this.paint,paper=this.paper,relief=this.relief;
    let r0=color>>16,g0=(color>>8)&255,b0=color&255;
    const r1=(to>>16),g1=(to>>8)&255,b1=to&255;
    if(wet>0){
      // Pick up the still-damp bed at the heel. Blend between optical absorption
      // and physical coverage, then let the brush shed this colour as it travels.
      let amount=0,R=0,G=0,B=0;
      const c=Math.min(knots[2]*S*.32,72*S);
      for(let i=-1;i<=1;i++)for(let j=-1;j<=1;j++){
        const x=Math.floor(knots[0]*S+i*c),y=Math.floor(knots[1]*S+j*c);
        if(x<0||x>=W||y<0||y>=H)continue;
        const at=(x+y*W)*4;
        R+=paint[at];G+=paint[at+1];B+=paint[at+2];amount++;
      }
      if(amount>0){
        const drag=(load,old)=> .62*(load*(1-wet)+old*wet)+.38*(Math.exp(Math.log(load+3)*(1-wet)+Math.log(old+3)*wet)-3);
        r0=drag(r0,R/amount);g0=drag(g0,G/amount);b0=drag(b0,B/amount);
      }
    }
    const small=clamp01(realWidth*.19+.15), detail=clamp01(S*.45);
    const warm=h[0]*.78, cool=t[0]*.74;
    const thickness=brush[5]*(.82+.18*h[3]);
    let deposits=0;
    for(let z=0;z<total;z++){
      const q=idx[z], y=Math.floor(q/bw), pix=(y+y0)*W+(q-y*bw+x0),i=pix*4;
      const pos=vv[q], f=pos*nLong, v=uu[q], d=Math.sqrt(1-depth[q]),rad=radius[q];
      depth[q]=0;
      const ripple=ramp(wob,f), load=ramp(flow,f);
      const lateral=(v+1)*.5*n;
      const s=9+lateral+ripple*.63+load*v*.29+.085*paper[pix]/64;
      const clump=ramp(t,s*.253+2.82+.28*ripple);
      const hair=ramp(h,s);
      const tip=ramp(t,s*1.88+.13*load);
      const thread=paper[pix]*.0125;
      // Feather the bundle and let the tooth of the canvas break dry paint.
      const rough=(.046+.082*dry)*small;
      const shape=(.55*hair+.45*clump+.22*tip+.4*ripple+.32*thread);
      const dist=(rad+.54)*d+shape*rough*rad;
      const bleed=Math.max(.50,rad*soft);
      const margin=rad-dist;
      let coverage=clamp01((margin+.54)/bleed);
      if(rad<.5)coverage*=rad*2;
      if(coverage<=0)continue;
      if(soft>.3) coverage=smooth(coverage);
      const tooth=hair*.46+clump*.51+thread*.69+.25*tip+.19*load;
      const skips=clamp01(1.21-dry*(1.10+1.93*tooth+.31*pos)-.09*Math.abs(v));
      const flowFactor=clamp01(1-.21*dry-.065*streak*small+.09*load+.08*clump);
      const a=clamp01(coverage*opa*skips*flowFactor);
      if(a<=.0001)continue;
      const blade=clamp01(1-Math.abs(margin-.5- .024*rad)/(1+rad*.057));
      const imp=thickness*(.53+blade*.27+hair*.14+tip*.09+clump*.16+.13*load);
      const variegation=small*streak*(clump*12+hair*6+tip*3+load*4);
      const incised=ridge*small*((ramp(h,s+.27)-hair)*(5+detail*4)+blade*(v<0?10:-6)+tip*3);
      const colour=incised+thread*(6.0-3*thickness)+variegation;
      const u=clamp01(pos+(clump*.21+hair*.08+ripple*.08)*small);
      const brown=(clump*warm+hair*cool)*small*streak;
      const r=r0+u*(r1-r0)+colour+brown*8,
            g=g0+u*(g1-g0)+colour+brown*1.6,
            b=b0+u*(b1-b0)+colour-brown*7;
      // Optical darkening at semi-opaque boundaries, an economical approximation
      // to subtractive mixing without transforming the whole canvas per mark.
      const m=(1-a)*.21;
      const rr=paint[i],gg=paint[i+1],bb=paint[i+2];
      const dr=r-rr,dg=g-gg,db=b-bb;
      paint[i]=rr+a*(dr-m*dr*dr/(Math.max(0,r)+rr+38));
      paint[i+1]=gg+a*(dg-m*dg*dg/(Math.max(0,g)+gg+38));
      paint[i+2]=bb+a*(db-m*db*db/(Math.max(0,b)+bb+38));
      const old=relief[pix];
      relief[pix]=Math.min(255,Math.max(0,old+a*(imp*164-old*(.52+.35*wet))));
      if(paint[i]!==rr||paint[i+1]!==gg||paint[i+2]!==bb||relief[pix]!==old)deposits++;
    }
    return deposits;
  }
  // Raking skylight across the wet relief. This is display-only. No surface
  // pixels from here are ever fed back into the paint mixture.
  expose(out, stride=this.width, x=0,y=0,w=this.width,h=this.height,local=false) {
    const p=this.paint,bump=this.relief,W=this.width,H=this.height;
    const strength=.095*clamp01(.32+this.scale*.28);
    for(let j=y;j<y+h;j++) {
      let p1=j*W+x, i=(local?(j-y)*stride:j*stride+x)*4;
      for(let k=x;k<x+w;k++,p1++,i+=4) {
        const o=p1*4;
        const v=k>0&&j>0&&k<W-1&&j<H-1?
          (bump[p1+1]-bump[p1-1]+1.47*(bump[p1+W]-bump[p1-W]))*strength:0;
        const s=v>0?v*1.16:v*.79;
        out[i]=p[o]+s;out[i+1]=p[o+1]+s;out[i+2]=p[o+2]+s*.94;out[i+3]=255;
      }
    }
    this.clearDirty();
  }
}
if(typeof module!=='undefined')module.exports=Easel;
