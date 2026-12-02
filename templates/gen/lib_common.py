import sys
sys.path.insert(0,'/tmp/claude-0/gen')
from vidlib import *
BASE=r"""
      function cam(t, x, y, d, ly) { camera.position.set(x + 0.06 * Math.sin(t * 0.4), y, d); camera.lookAt(x, ly, 0); camera.updateMatrixWorld(); }
      function mkLabel(txt, bg, fg, w) {
        var c = document.createElement("canvas"); c.width = 384; c.height = 128; var x = c.getContext("2d");
        x.fillStyle = bg; x.beginPath(); x.moveTo(24, 6); x.lineTo(360, 6); x.quadraticCurveTo(378, 6, 378, 24); x.lineTo(378, 104); x.quadraticCurveTo(378, 122, 360, 122); x.lineTo(24, 122); x.quadraticCurveTo(6, 122, 6, 104); x.lineTo(6, 24); x.quadraticCurveTo(6, 6, 24, 6); x.fill();
        x.fillStyle = fg; x.font = "700 44px monospace"; x.textAlign = "center"; x.textBaseline = "middle"; x.fillText(txt, 192, 66);
        return new THREE.Mesh(new THREE.PlaneGeometry(w || 1.5, (w || 1.5) / 3), new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(c), transparent: true, depthWrite: false }));
      }
      function mkCP(w, h, pw, ph) { var c = document.createElement("canvas"); c.width = pw; c.height = ph; var m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(c), transparent: true, depthWrite: false })); return { m: m, c: c.getContext("2d"), w: pw, h: ph }; }
      function upd(p) { p.m.material.map.needsUpdate = true; }
      function rr(c, x, y, w, h, r) { c.beginPath(); c.moveTo(x + r, y); c.lineTo(x + w - r, y); c.quadraticCurveTo(x + w, y, x + w, y + r); c.lineTo(x + w, y + h - r); c.quadraticCurveTo(x + w, y + h, x + w - r, y + h); c.lineTo(x + r, y + h); c.quadraticCurveTo(x, y + h, x, y + h - r); c.lineTo(x, y + r); c.quadraticCurveTo(x, y, x + r, y); c.closePath(); }
"""
TAGS=lambda p,a,b,txt: ["    "+tag(p,'a',a+0.1,round(b-a-0.2,2),txt),"    "+illu(p,a+0.1,round(b-a-0.1,2))]
def mkstage(v):
    def stage(n,p,T0,T1,txt,chips,render,lib=''):
        v.build(n,p,T0,T1,TAGS(p,T0,T1,txt),chips,LIGHT+BASE+lib+render,extra=monocss(p))
    return stage
