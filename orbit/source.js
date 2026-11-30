import * as T from "three";
import {OrbitControls} from "three/examples/jsm/controls/OrbitControls.js";

import {Line2} from "three/examples/jsm/lines/Line2.js";
import {LineGeometry} from "three/examples/jsm/lines/LineGeometry.js";
import {LineMaterial} from "three/examples/jsm/lines/LineMaterial.js";

const stage=document.querySelector("#stage"), canvas=stage.querySelector("canvas");
const reset=document.querySelector("#reset"), legend=document.querySelector("#legend");
const coords=document.querySelector("#coords");
const post=(type,extra={})=>parent.postMessage({isStreamlitMessage:true,type,...extra},"*");
const reportHeight=()=>post("streamlit:setFrameHeight",{height:document.body.scrollHeight});
const palette=["#176c87","#aa5828","#624691","#227663","#8a4168","#47437d"];
const scene=new T.Scene();
scene.background=new T.Color("#f7fafb");
const camera=new T.PerspectiveCamera(37,1,.01,100);
camera.up.set(0,0,1);
let renderer,controls,root,revision,mid,span,frame=0;
function draw(){
  if(renderer&&!frame) frame=requestAnimationFrame(()=>{
    frame=0;renderer.render(scene,camera);
  });
}
function home(){
  controls.target.set(0,0,0);
  camera.position.set(2.85,3.2,2.45);
  camera.zoom=1;camera.updateProjectionMatrix();controls.update();draw();
}
try{
  renderer=new T.WebGLRenderer({canvas,antialias:true});
  renderer.setPixelRatio(Math.min(devicePixelRatio,2));
  controls=new OrbitControls(camera,canvas);
  controls.enableDamping=false;
  controls.minPolarAngle=.015;controls.maxPolarAngle=Math.PI-.015;
  controls.minDistance=.45;controls.maxDistance=18;
  controls.addEventListener("change",draw);
  scene.add(new T.HemisphereLight(0xffffff,0xb6bbcc,1.55));
  const light=new T.DirectionalLight(0xfff6dc,2.0);
  light.position.set(3,-4,6);scene.add(light);
  reset.onclick=home;
  home();
}catch(e){
  document.querySelector("#status").textContent="Die 3D-Ansicht benötigt WebGL. Bitte aktiviere die Grafikbeschleunigung im Browser.";
}
function vec(p){return new T.Vector3(...p).sub(mid).multiplyScalar(2/span);}
function line(group,points,color,hidden=false,width=1){
  if(width>1){
    const geometry=new LineGeometry();
    geometry.setPositions(points.flatMap(p=>p.toArray()));
    const material=new LineMaterial({color,linewidth:width,depthWrite:false});
    const stroke=new Line2(geometry,material);
    stroke.renderOrder=2;group.add(stroke);
    return;
  }
  const geo=new T.BufferGeometry().setFromPoints(points);
  const style={color,depthWrite:false,depthFunc:hidden?T.GreaterDepth:T.LessEqualDepth};
  const mat=hidden?new T.LineDashedMaterial({...style,dashSize:.045,gapSize:.035}):new T.LineBasicMaterial(style);
  const obj=new T.Line(geo,mat);
  if(hidden)obj.computeLineDistances();
  obj.renderOrder=hidden?3:2;group.add(obj);
}
function label(group,text,position,size=.105,offset=false){
  const c=document.createElement("canvas");
  const ctx=c.getContext("2d");ctx.font="bold 32px sans-serif";
  c.width=Math.ceil(ctx.measureText(text).width)+16;c.height=48;
  ctx.font="bold 32px sans-serif";ctx.lineWidth=5;ctx.lineJoin="round";ctx.strokeStyle="white";ctx.strokeText(text,8,34);ctx.fillStyle="#243b49";ctx.fillText(text,8,34);
  const map=new T.CanvasTexture(c);map.colorSpace=T.SRGBColorSpace;
  const material=new T.SpriteMaterial({map,depthWrite:false});
  const sprite=new T.Sprite(material);sprite.position.copy(position);
  if(offset)sprite.center.set(-.1,-.08);
  sprite.scale.set(size*c.width/c.height,size,1);group.add(sprite);
}
function axes(group){
  const origin=vec([0,0,0]);
  const step=Math.max(1,Math.ceil(span/6));
  label(group,"0",origin,.09,true);
  for(let i=0;i<3;i++){
    const start=origin.clone(), end=origin.clone();
    start.setComponent(i,-1.1);end.setComponent(i,1.1);
    line(group,[start,end],"#526977");
    const center=mid.getComponent(i);
    for(let value=Math.ceil((center-span/2)/step)*step;value<=center+span/2;value+=step){
      if(value===0)continue;
      const p=origin.clone();p.setComponent(i,(value-center)*2/span);
      const tick=p.clone();tick.setComponent((i+1)%3,tick.getComponent((i+1)%3)-.04);
      line(group,[p,tick],"#526977");label(group,String(value),tick,.09,true);
    }
    label(group,["x","y","z"][i],end,.12,true);
  }
}
function surface(group,data,vertices,layer){
  const edges=new Set();
  data.polygons.forEach((face,index)=>{
    const positions=[];
    for(let i=1;i<face.length-1;i++)
      for(const id of [face[0],face[i],face[i+1]])positions.push(...vertices[id].toArray());
    const geo=new T.BufferGeometry();
    geo.setAttribute("position",new T.Float32BufferAttribute(positions,3));geo.computeVertexNormals();
    for(const side of [T.FrontSide,T.BackSide]){
      const color=new T.Color(data.colors[index]);
      if(side===T.BackSide)color.multiplyScalar(.66);
      const mat=new T.MeshStandardMaterial({color,side,flatShading:true,roughness:.88,
        transparent:false,opacity:1,depthWrite:true,polygonOffset:true,polygonOffsetFactor:1,polygonOffsetUnits:2+4*layer});
      group.add(new T.Mesh(geo,mat));
    }
    face.forEach((a,i)=>{
      const b=face[(i+1)%face.length],key=[Math.min(a,b),Math.max(a,b)].join(":");
      if(edges.has(key))return;
      edges.add(key);
      line(group,[vertices[a],vertices[b]],"#253640",false,1.8);
      line(group,[vertices[a],vertices[b]],"#99a5ad",true);
    });
  });
}
function clearScene(){
  if(!root)return;
  root.traverse(o=>{o.geometry?.dispose();o.material?.map?.dispose();o.material?.dispose();});
  scene.remove(root);legend.replaceChildren();coords.textContent="";
}
function render(data){
  if(!renderer)return;
  clearScene();root=new T.Group();scene.add(root);
  mid=new T.Vector3(...data.center);span=data.span;axes(root);
  const markers=[];
  data.traces.forEach((trace,index)=>{
    const group=new T.Group();root.add(group);
    const vs=trace.points.map(vec),color=trace.color||palette[index%palette.length];
    if(trace.polygons)surface(group,trace,vs,index);
    else{
      if(trace.mode.includes("lines"))line(group,vs,color,false,3);
      if(trace.mode.includes("markers"))vs.forEach((v,i)=>{
        const dot=new T.Mesh(new T.SphereGeometry(.022,12,10),new T.MeshBasicMaterial({color}));
        dot.position.copy(v);dot.userData.text=trace.name+" ("+trace.points[i].map(x=>Number(x.toFixed(3)).toLocaleString("de-DE")).join(" | ")+")";
        group.add(dot);markers.push(dot);
        if(vs.length===1){
          const name=trace.name.replace(/^(Punkt|Lotfuß) /,"");
          label(group,name,v,.14,true);
        }else if(["AB","AC","AD"].includes(trace.name)&&vs.length===2){
          if(i===1||trace.name==="AB")label(group,trace.name[i],v,.14,true);
        }
      });
    }
    const button=document.createElement("button");button.textContent=trace.name;
    const swatch=document.createElement("span");
    swatch.className="swatch";
    swatch.style.backgroundColor=trace.colors?.[0]||color;
    button.prepend(swatch);
    button.setAttribute("aria-pressed","true");
    button.onclick=()=>{group.visible=!group.visible;button.setAttribute("aria-pressed",String(group.visible));draw();};
    legend.append(button);
  });
  const ray=new T.Raycaster();
  canvas.onpointermove=ev=>{
    if(ev.buttons){coords.textContent="";return;}
    const box=canvas.getBoundingClientRect();
    ray.setFromCamera({x:2*(ev.clientX-box.left)/box.width-1,y:1-2*(ev.clientY-box.top)/box.height},camera);
    coords.textContent=ray.intersectObjects(markers.filter(o=>o.parent.visible))[0]?.object.userData.text||"";
  };
  canvas.onpointerleave=()=>{coords.textContent="";};
  if(revision!==data.revision){home();revision=data.revision;}
  resize();
}
function resize(){
  if(renderer){
    const w=stage.clientWidth,h=stage.clientHeight;
    camera.aspect=w/h;camera.updateProjectionMatrix();renderer.setSize(w,h,false);draw();
  }
  reportHeight();
}
new ResizeObserver(resize).observe(stage);
window.addEventListener("message",e=>{
  if(e.source===parent&&e.data.type==="streamlit:render")render(e.data.args);
});
post("streamlit:componentReady",{apiVersion:1});reportHeight();
