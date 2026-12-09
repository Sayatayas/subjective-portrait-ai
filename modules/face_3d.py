
import streamlit as st
import streamlit.components.v1 as components
import json


def show_3d_constructor():
    st.subheader("3D-конструктор субъективного портрета")
    st.caption("Демонстрационная модель. Используйте только вымышленные данные.")

    html = r"""
    <!DOCTYPE html>
    <html>
    <head>
    <meta charset="UTF-8">
    <style>
      body { margin:0; font-family:Arial,sans-serif; background:#f4f5f7; }
      #layout { display:flex; gap:12px; height:650px; }
      #scene { flex:1; min-width:0; background:#e5e7eb; border-radius:12px; }
      #controls { width:260px; overflow-y:auto; padding:12px; background:white; border-radius:12px; }
      label { display:block; font-size:13px; margin:14px 0 5px; }
      input { width:100%; }
      button { padding:8px 12px; margin:4px 0; cursor:pointer; }
      @media(max-width:650px) {
        #layout { flex-direction:column; height:auto; }
        #scene { height:430px; }
        #controls { width:auto; }
      }
    </style>
    </head>
    <body>
    <div id="layout">
      <div id="scene"></div>
      <div id="controls">
        <h3>Черты лица</h3>
        <p>Перетаскивайте мышью для вращения головы.</p>
        <div id="sliders"></div>
        <button onclick="resetModel()">Сбросить изменения</button>
      </div>
    </div>

    <script type="module">
    import * as THREE from
      'https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.js';

    const scene = new THREE.Scene();
    scene.background = new THREE.Color(0xe5e7eb);

    const camera = new THREE.PerspectiveCamera(35, 1, 0.1, 100);
    camera.position.set(0, 0, 7);

    const renderer = new THREE.WebGLRenderer({antialias:true});
    renderer.setPixelRatio(Math.min(devicePixelRatio,2));
    document.getElementById('scene').appendChild(renderer.domElement);

    scene.add(new THREE.HemisphereLight(0xffffff,0x777777,2));
    const light = new THREE.DirectionalLight(0xffffff,2);
    light.position.set(3,4,5);
    scene.add(light);

    const head = new THREE.Group();
    scene.add(head);

    const skin = new THREE.MeshStandardMaterial({
      color:0xd9aa8c, roughness:0.85
    });

    function sphere(name, scale, position, material=skin) {
      const mesh = new THREE.Mesh(
        new THREE.SphereGeometry(1,48,32), material
      );
      mesh.name=name;
      mesh.scale.set(...scale);
      mesh.position.set(...position);
      head.add(mesh);
      return mesh;
    }

    const face = sphere('face',[1.05,1.4,0.78],[0,0.1,0]);
    sphere('jaw',[0.88,0.65,0.72],[0,-0.65,0]);
    sphere('chin',[0.48,0.3,0.55],[0,-1.12,0.12]);

    const eyeMat = new THREE.MeshStandardMaterial({color:0x443027});
    const white = new THREE.MeshStandardMaterial({color:0xf1e9df});
    const dark = new THREE.MeshStandardMaterial({color:0x29201c});

    const eyes=[];
    const brows=[];
    for(const x of [-0.4,0.4]) {
      const eye=sphere('eye',[0.23,0.13,0.12],[x,0.25,0.68],white);
      eyes.push(eye);
      sphere('iris',[0.075,0.08,0.045],[x,0.25,0.79],eyeMat);
      sphere('pupil',[0.035,0.045,0.02],[x,0.25,0.83],dark);
      const brow=sphere('brow',[0.28,0.065,0.09],[x,0.47,0.68],dark);
      brows.push(brow);
    }

    const nose=sphere('nose',[0.16,0.34,0.22],[0,-0.02,0.76]);
    const noseTip=sphere('noseTip',[0.19,0.13,0.18],[0,-0.22,0.88]);

    const mouth=sphere('mouth',[0.31,0.075,0.09],[0,-0.57,0.72],
      new THREE.MeshStandardMaterial({color:0x8f514c}));
    const upperLip=sphere('upperLip',[0.3,0.055,0.09],[0,-0.52,0.76]);
    const ears=[];
    for(const x of [-1.04,1.04]) {
      ears.push(sphere('ear',[0.2,0.34,0.16],[x,-0.05,0]));
    }

    // Шея
    sphere('neck',[0.38,0.55,0.38],[0,-1.55,-0.08]);

    // Переменные модели
    const initial = {
      faceWidth:1,
      jawWidth:1,
      chinLength:1,
      eyeSize:1,
      eyeDistance:1,
      noseWidth:1,
      noseLength:1,
      lipWidth:1,
      earSize:1
    };

    const values={...initial};

    const definitions=[
      ['Ширина лица','faceWidth',0.75,1.3],
      ['Ширина челюсти','jawWidth',0.65,1.35],
      ['Длина подбородка','chinLength',0.65,1.4],
      ['Размер глаз','eyeSize',0.7,1.35],
      ['Расстояние между глазами','eyeDistance',0.75,1.3],
      ['Ширина носа','noseWidth',0.65,1.4],
      ['Длина носа','noseLength',0.7,1.4],
      ['Ширина губ','lipWidth',0.65,1.4],
      ['Размер ушей','earSize',0.7,1.4]
    ];

    const sliders=document.getElementById('sliders');

    definitions.forEach(([label,key,min,max])=>{
      const wrap=document.createElement('div');
      const title=document.createElement('label');
      title.textContent=label;
      const input=document.createElement('input');
      input.type='range';
      input.min=min;
      input.max=max;
      input.step=0.01;
      input.value=initial[key];
      input.addEventListener('input',()=>{
        values[key]=Number(input.value);
        updateModel();
      });
      wrap.append(title,input);
      sliders.appendChild(wrap);
    });

    function updateModel(){
      face.scale.x=1.05*values.faceWidth;
      head.getObjectByName('jaw').scale.x=0.88*values.jawWidth;
      head.getObjectByName('chin').scale.y=0.3*values.chinLength;

      eyes.forEach(e=>{
        e.scale.x=0.23*values.eyeSize;
        e.scale.y=0.13*values.eyeSize;
      });

      brows.forEach((b,i)=>{
        b.position.x=(i===0?-1:1)*0.4*values.eyeDistance;
      });

      nose.scale.x=0.16*values.noseWidth;
      nose.scale.y=0.34*values.noseLength;
      noseTip.scale.x=0.19*values.noseWidth;

      mouth.scale.x=0.31*values.lipWidth;
      upperLip.scale.x=0.3*values.lipWidth;

      ears.forEach(e=>{
        e.scale.set(
          0.2*values.earSize,
          0.34*values.earSize,
          0.16*values.earSize
        );
      });
    }

    window.resetModel=()=>{
      Object.assign(values,initial);
      document.querySelectorAll('input[type=range]')
        .forEach(i=>i.value=1);
      updateModel();
    };

    // Вращение мышью
    let dragging=false,px=0,py=0;
    renderer.domElement.addEventListener('pointerdown',e=>{
      dragging=true;px=e.clientX;py=e.clientY;
      renderer.domElement.setPointerCapture(e.pointerId);
    });
    renderer.domElement.addEventListener('pointerup',()=>dragging=false);
    renderer.domElement.addEventListener('pointermove',e=>{
      if(!dragging)return;
      head.rotation.y+=(e.clientX-px)*0.01;
      head.rotation.x+=(e.clientY-py)*0.01;
      head.rotation.x=Math.max(-0.7,Math.min(0.7,head.rotation.x));
      px=e.clientX;py=e.clientY;
    });

    renderer.domElement.addEventListener('wheel',e=>{
      camera.position.z=Math.max(4,Math.min(10,camera.position.z+e.deltaY*0.005));
    });

    function resize(){
      const w=document.getElementById('scene').clientWidth;
      const h=document.getElementById('scene').clientHeight;
      camera.aspect=w/h;
      camera.updateProjectionMatrix();
      renderer.setSize(w,h);
    }
    new ResizeObserver(resize).observe(document.getElementById('scene'));
    resize();

    function animate(){
      requestAnimationFrame(animate);
      renderer.render(scene,camera);
    }
    animate();
    </script>
    </body>
    </html>
    """

    components.html(html, height=670, scrolling=False)
