(function(){
var reduz=matchMedia('(prefers-reduced-motion: reduce)').matches;
var cv=document.querySelector('canvas.lat');if(!cv||reduz)return;
var cx=cv.getContext('2d'),W,H,d=Math.min(2,devicePixelRatio||1),t0=performance.now(),mx=0,my=0;
function rs(){var r=cv.getBoundingClientRect();W=r.width;H=r.height;cv.width=W*d;cv.height=H*d;cx.setTransform(d,0,0,d,0,0)}
function star(x,y,s){cx.beginPath();for(var k=0;k<2;k++){var a0=k*Math.PI/4;for(var j=0;j<4;j++){var a=a0+j*Math.PI/2,b=a0+(j+1)*Math.PI/2;cx.moveTo(x+Math.cos(a)*s,y+Math.sin(a)*s);cx.lineTo(x+Math.cos(b)*s,y+Math.sin(b)*s)}}cx.stroke()}
function draw(t){var e=(t-t0)/1000;cx.clearRect(0,0,W,H);cx.strokeStyle='#0E0E10';cx.lineWidth=1;var g=56,off=(e*8)%g;
for(var y=-g;y<H+g;y+=g)for(var x=-g;x<W+g;x+=g){var px=x+off+mx*18,py=y+my*18,dx=(px-W*.65)/W,dy=(py-H*.5)/H,dd=Math.sqrt(dx*dx+dy*dy),a=.14*Math.max(0,1-dd*1.6)*(.6+.4*Math.sin(e*1.2+x*.01+y*.013));if(a<.004)continue;cx.globalAlpha=a;star(px,py,24)}
cx.globalAlpha=1;requestAnimationFrame(draw)}
rs();addEventListener('resize',rs);addEventListener('pointermove',function(e){mx=e.clientX/innerWidth-.5;my=e.clientY/innerHeight-.5});requestAnimationFrame(draw);
})();
