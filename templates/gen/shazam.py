import sys
sys.path.insert(0,'/tmp/claude-0/gen')
from vidlib import *
v=V('shazam',('assets/beads.js','assets/abs.js','assets/cab.js','assets/wd.js'))
TAGS=lambda p,a,b,txt: ["    "+tag(p,'a',a+0.1,round(b-a-0.2,2),txt),"    "+illu(p,a+0.1,round(b-a-0.1,2))]
LIB=r"""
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
      function trk(k, x) { return 0.5 + 0.28 * Math.sin(x * 6 + k * 2.1) * (k === 1 ? 0.6 : 1) + 0.1 * Math.sin(x * 17 + k); }
      function bright(x, y, noise) { var b = 0; for (var k = 0; k < 3; k++) { var d = (y - trk(k, x)) / 0.035; b = Math.max(b, Math.exp(-d * d)); } return Math.min(1, b + noise * (0.18 + 0.25 * Math.abs(Math.sin(x * 91 + y * 57 + 3)))); }
      function drawSpec(p, prog, noise, wave, peaks, pairs, fadeNoise) {
        var c = p.c, W = p.w, H = p.h; c.clearRect(0, 0, W, H); c.fillStyle = "#07101f"; rr(c, 0, 0, W, H, 28); c.fill();
        var NX = 56, NY = 40, cw = (W - 40) / NX, ch = (H - 40) / NY, cols = Math.floor(NX * prog);
        for (var i = 0; i < cols; i++) for (var j = 0; j < NY; j++) { var x = i / NX, y = 1 - j / NY, b = bright(x, y, noise); if (fadeNoise) { var core = bright(x, y, 0); b = core > 0.4 ? core : b * (1 - fadeNoise); } var r = Math.floor(30 + 225 * b), g = Math.floor(40 + 190 * b * b), bl = Math.floor(90 + 60 * (1 - b)); c.fillStyle = "rgb(" + r + "," + g + "," + bl + ")"; c.fillRect(20 + i * cw, 20 + j * ch, cw + 0.5, ch + 0.5); }
        var PK = []; for (var k = 0; k < 3; k++) for (var q = 1; q <= 4; q++) { var x2 = (q * 0.2 - 0.05 + k * 0.03); PK.push([x2, trk(k, x2)]); }
        if (peaks > 0) PK.forEach(function (a, i) { if (i / PK.length > peaks) return; c.strokeStyle = "#ffffff"; c.lineWidth = 5; c.beginPath(); c.arc(20 + a[0] * (W - 40), 20 + (1 - a[1]) * (H - 40), 16, 0, 6.2832); c.stroke(); });
        if (pairs > 0) { c.strokeStyle = "#38d27a"; c.lineWidth = 4; for (var i = 0; i < PK.length - 1; i += 1) { if (i / PK.length > pairs) break; c.beginPath(); c.moveTo(20 + PK[i][0] * (W - 40), 20 + (1 - PK[i][1]) * (H - 40)); c.lineTo(20 + PK[i + 1][0] * (W - 40), 20 + (1 - PK[i + 1][1]) * (H - 40)); c.stroke(); } }
        upd(p);
      }
      function mkPhone() { var g = new THREE.Group(), b = new THREE.Mesh(new THREE.BoxGeometry(1.2, 2.3, 0.1), HF.std(0x1d2230, { metalness: 0.6 })); g.add(b); var s = new THREE.Mesh(new THREE.BoxGeometry(1.05, 2.1, 0.02), new THREE.MeshBasicMaterial({ color: 0x14325a })); s.position.z = 0.06; g.add(s); var lg = mkLabel("S", "#2a6ad0", "#fff", 0.6); lg.position.set(0, 0.2, 0.08); g.add(lg); return { group: g, scr: s }; }
"""
def stage(n,p,T0,T1,txt,chips,render,extra='',tags=None):
    v.build(n,p,T0,T1,tags or TAGS(p,T0,T1,txt),chips,LIGHT+LIB+render,extra=extra+monocss(p))
# A
chips=[("name",0.4,11.5,"SHAZAM RECONNAÎT LA MUSIQUE",'neon',290,'#4aa8ff'),("sec",2.2,4.6,"EN QUELQUES SECONDES",'s',370,Y),("noise",4.7,7.6,"BRUIT, VOIX, GENS AUTOUR",'s',370,R),("notlike",8.7,10.1,"PAS COMME TOI",'s',450,Y),("print",10.2,11.6,"UNE EMPREINTE",'s',450,G)]
stage('stageA','za',0,11.7,"LE TÉLÉPHONE",chips,r"""
      var ph = mkPhone(); ph.group.position.set(1.0, -0.2, 0.5); ph.group.rotation.set(0, -0.3, 0.1); scene.add(ph.group);
      var sp = new THREE.Mesh(new THREE.BoxGeometry(1.0, 1.9, 0.9), HF.std(0x2a3550, { metalness: 0.4 })); sp.position.set(-1.5, -0.3, 0); scene.add(sp); var cn = new THREE.Mesh(new THREE.CylinderGeometry(0.28, 0.28, 0.1, 20), HF.std(0x0a0d14)); cn.rotation.x = Math.PI / 2; cn.position.set(-1.5, -0.6, 0.48); scene.add(cn);
      var RG = []; for (var i = 0; i < 4; i++) { var r = new THREE.Mesh(new THREE.TorusGeometry(1, 0.03, 6, 40), new THREE.MeshBasicMaterial({ color: 0xffc41a, transparent: true, opacity: 0 })); r.position.set(-1.5, -0.6, 0.5); scene.add(r); RG.push(r); }
      var NZ = []; for (var i = 0; i < 24; i++) { var m = new THREE.Mesh(new THREE.SphereGeometry(0.05, 6, 5), new THREE.MeshBasicMaterial({ color: 0x9aa3b8, transparent: true, opacity: 0 })); scene.add(m); NZ.push(m); }
      var ttl = mkLabel("TITRE", "#38d27a", "#04230f", 1.2); ttl.position.set(1.0, 1.4, 0.7); scene.add(ttl);
      function renderAt(t) {
        if (t > T1 + 0.05) return;
        cam(t, 0, 0.0, 15.5, 0.2);
        RG.forEach(function (r, i) { var u = (t * 0.45 + i / 4) % 1; r.scale.setScalar(0.3 + 2.8 * u); r.material.opacity = 0.7 * (1 - u) * ease(seg(t, 0.6, 1.2)); });
        var nz = ease(seg(t, 4.7, 5.3)) * (1 - ease(seg(t, 7.8, 8.4))); NZ.forEach(function (m, i) { var a = (t * 0.7 + rnd(i, 1)) * 6.28; m.position.set(Math.cos(a) * (1.6 + 1.4 * rnd(i, 2)), Math.sin(a * 0.7) * (1.8 + rnd(i, 3)), 0.3); m.material.opacity = nz * 0.8; });
        var tv = ease(seg(t, 3.5, 4.1)); ttl.visible = tv > 0.01; ttl.scale.setScalar(Math.max(0.01, tv)); ph.scr.material.color.setHex(tv > 0.5 ? 0x38d27a : 0x14325a);
        renderer.render(scene, camera);
      }
""")
# B
chips=[("sound",12.1,21.9,"LE SON",'neon',290,'#4aa8ff'),("rec",13.2,15.7,"QUELQUES SECONDES D'ENREGISTREMENT",'s',370,Y),("img",16.2,17.9,"TRANSFORMÉ EN IMAGE",'s',370,G),("notes",18.1,21.9,"NOTES FORTES, NOTES FAIBLES",'s',370,BL)]
stage('stageB','zb',11.7,22.0,"LE SON",chips,r"""
      var sp = mkCP(3.7, 3.0, 740, 600); sp.m.position.set(0, -0.1, 0); scene.add(sp.m);
      function renderAt(t) {
        if (t < T0 - 0.05 || t > T1 + 0.05) return;
        cam(t, 0, 0, 12, -0.1);
        var prog = ease(seg(t, 16.4, 18.2)); var rec = ease(seg(t, 13.2, 15.7));
        if (t < 16.4) { var c = sp.c; c.clearRect(0, 0, sp.w, sp.h); c.fillStyle = "#07101f"; rr(c, 0, 0, sp.w, sp.h, 28); c.fill(); c.strokeStyle = "#ffc41a"; c.lineWidth = 5; c.beginPath(); for (var x = 20; x < 20 + 700 * rec; x += 3) { var y = 300 + 120 * Math.sin(x * 0.09 + t * 4) * Math.sin(x * 0.011) + 25 * Math.sin(x * 0.8); x === 20 ? c.moveTo(x, y) : c.lineTo(x, y); } c.stroke(); upd(sp); }
        else drawSpec(sp, prog, 0.0, 0, 0, 0, 0);
        renderer.render(scene, camera);
      }
""")
# C
chips=[("print",22.9,30.9,"L'EMPREINTE",'neon',290,'#ffc41a'),("peaks",23.9,26.0,"LES POINTS LES PLUS FORTS",'s',370,Y),("noise",26.3,27.5,"RÉSISTENT AU BRUIT",'s',370,G),("codes",27.6,30.9,"PAIRES DE POINTS : PETITS CODES",'s',370,BL)]
stage('stageC','zc',22.0,31.0,"L'EMPREINTE",chips,r"""
      var sp = mkCP(3.7, 3.0, 740, 600); sp.m.position.set(0, 0.2, 0); scene.add(sp.m);
      var CD = []; for (var i = 0; i < 5; i++) { var m = mkLabel(["A7-3F", "09-C2", "5E-B1", "D4-7A", "22-9E"][i], "#38d6ff", "#03242c", 1.0); m.position.set(-1.3 + i * 0.65, -1.7 + 0.15 * (i % 2), 0.2); scene.add(m); CD.push(m); }
      function renderAt(t) {
        if (t < T0 - 0.05 || t > T1 + 0.05) return;
        cam(t, 0, 0, 12.5, -0.1);
        drawSpec(sp, 1, 0.7, 0, ease(seg(t, 23.9, 25.8)), ease(seg(t, 27.6, 29.6)), ease(seg(t, 26.3, 27.4)));
        CD.forEach(function (m, i) { var a = ease(seg(t, 28.4 + i * 0.4, 28.9 + i * 0.4)); m.visible = a > 0.01; m.scale.setScalar(Math.max(0.01, a)); });
        renderer.render(scene, camera);
      }
""")
# D
chips=[("search",31.9,40.3,"LA RECHERCHE",'neon',290,'#4aa8ff'),("base",32.9,36.0,"UNE BASE DE MILLIONS DE CHANSONS",'s',370,Y),("send",36.4,38.5,"LE TÉLÉPHONE ENVOIE SES CODES",'s',370,BL),("match",38.6,40.3,"BEAUCOUP EN COMMUN",'s',370,G)]
stage('stageD','zd',31.0,40.4,"LA BASE",chips,r"""
      var ph = mkPhone(); ph.group.scale.setScalar(0.7); ph.group.position.set(-1.9, 0.3, 0); scene.add(ph.group);
      var db = mkCP(2.6, 3.4, 520, 680); db.m.position.set(1.1, 0.2, 0); scene.add(db.m);
      var CD = []; for (var i = 0; i < 6; i++) { var m = mkLabel("A7-3F", "#38d6ff", "#03242c", 0.8); scene.add(m); CD.push(m); }
      var SONGS = ["Chanson 1", "Chanson 2", "Chanson 3", "Chanson 4", "Chanson 5", "Chanson 6"], SC = [0.35, 0.2, 0.9, 0.15, 0.3, 0.25];
      function drawDB(t) { var c = db.c; c.clearRect(0, 0, db.w, db.h); c.fillStyle = "rgba(14,20,38,0.95)"; rr(c, 4, 4, db.w - 8, db.h - 8, 30); c.fill(); c.strokeStyle = "#ffc41a"; c.lineWidth = 6; c.stroke(); c.font = "700 36px monospace"; c.fillStyle = "#ffc41a"; c.fillText("BASE", 30, 60); var n = Math.floor(6 * ease(seg(t, 33.0, 35.2))); for (var i = 0; i < 6; i++) { if (i >= n) break; var y = 90 + i * 96, m = ease(seg(t, 38.0 + i * 0.1, 39.6)) * SC[i]; c.fillStyle = "#e4e8f2"; c.font = "700 30px monospace"; c.fillText(SONGS[i], 30, y + 30); c.fillStyle = i === 2 ? "#38d27a" : "#4a86f0"; c.fillRect(30, y + 42, 440 * m, 26); } upd(db); }
      function renderAt(t) {
        if (t < T0 - 0.05 || t > T1 + 0.05) return;
        cam(t, 0, 0.2, 15.5, 0.2);
        drawDB(t);
        CD.forEach(function (m, i) { var u = seg(t, 36.4 + i * 0.25, 37.6 + i * 0.25); m.visible = u > 0 && u < 1; m.position.set(lerp(-1.6, 0.0, u), lerp(0.3, 0.5 - 0.2 * i, u), 0.4); });
        renderer.render(scene, camera);
      }
""")
# E
chips=[("confirm",41.5,47.6,"LA CONFIRMATION",'neon',290,'#38d27a'),("order",42.8,45.9,"BON ORDRE, MÊME RYTHME",'s',370,Y),("title",46.4,47.7,"LE TITRE S'AFFICHE",'s',370,G)]
stage('stageE','ze',40.4,47.8,"LA CONFIRMATION",chips,r"""
      var ln = []; var A = [], B = []; for (var i = 0; i < 9; i++) { var a = new THREE.Mesh(new THREE.SphereGeometry(0.1, 8, 6), new THREE.MeshBasicMaterial({ color: 0x38d6ff })), b = new THREE.Mesh(new THREE.SphereGeometry(0.1, 8, 6), new THREE.MeshBasicMaterial({ color: 0xffc41a })); scene.add(a); scene.add(b); A.push(a); B.push(b); var l = HF.makeBeam(0x38d27a); scene.add(l); ln.push(l); }
      var la = mkLabel("TON SON", "#38d6ff", "#03242c", 2.2), lb = mkLabel("LA BASE", "#ffc41a", "#1a1400", 2.2); la.position.set(0, 1.5, 0.2); lb.position.set(0, -0.3, 0.2); scene.add(la); scene.add(lb);
      var ti = mkLabel("TITRE !", "#38d27a", "#04230f", 2.2); ti.position.set(0, -1.7, 0.3); scene.add(ti);
      var PX = [0.0, 0.5, 0.9, 1.6, 2.0, 2.6, 3.0, 3.5, 4.0];
      function renderAt(t) {
        if (t < T0 - 0.05 || t > T1 + 0.05) return;
        cam(t, 0, 0.3, 15, 0.3);
        var sh = lerp(0.9, 0.0, ease(seg(t, 42.0, 44.4)));
        for (var i = 0; i < 9; i++) { A[i].position.set(-2.0 + PX[i] * 0.95, 1.0, 0.1); B[i].position.set(-2.0 + PX[i] * 0.95 + sh * 3.0 * (i % 2 ? 1 : -1) * 0.15 + sh * 1.2, -0.8, 0.1); var ok = sh < 0.05; HF.setBeam(ln[i], A[i].position, B[i].position, 0.02, ok ? 0.9 : 0.15); }
        var tv = ease(seg(t, 46.4, 47.0)); ti.visible = tv > 0.01; ti.scale.setScalar(Math.max(0.01, tv));
        renderer.render(scene, camera);
      }
""")
# F final
chips=[("s1",48.4,52.9,"UNE IMAGE DU SON",'s',290,BL),("s2",49.2,52.9,"DES POINTS FORTS",'s',370,Y),("s3",50.3,52.9,"DES CODES QU'ON COMPARE",'s',450,G)]
body=LIGHT+LIB+r"""
      var ph = mkPhone(); ph.group.position.set(1.0, -0.2, 0.5); ph.group.rotation.set(0, -0.3, 0.1); scene.add(ph.group);
      var sp = new THREE.Mesh(new THREE.BoxGeometry(1.0, 1.9, 0.9), HF.std(0x2a3550, { metalness: 0.4 })); sp.position.set(-1.5, -0.3, 0); scene.add(sp);
      var RG = []; for (var i = 0; i < 4; i++) { var r = new THREE.Mesh(new THREE.TorusGeometry(1, 0.03, 6, 40), new THREE.MeshBasicMaterial({ color: 0xffc41a, transparent: true, opacity: 0 })); r.position.set(-1.5, -0.6, 0.5); scene.add(r); RG.push(r); }
      function renderAt(t) {
        if (t < T0 - 0.05 || t > T1 + 0.05) return;
        cam(t, 0, 0.0, 15.5, 0.2);
        RG.forEach(function (r, i) { var u = (t * 0.45 + i / 4) % 1; r.scale.setScalar(0.3 + 2.8 * u); r.material.opacity = 0.7 * (1 - u); });
        renderer.render(scene, camera);
      }
"""
final_stage(v,'stageF','zf',47.8,58.06,("LE RÉSUMÉ",52.7),("ET TOI ?",52.9),chips,51.4,52.8,(52.8,"Quelle est la dernière<br>chanson que tu as<br>shazamée ?"),53.5,53.7,55.5,56.2,body)
st=[('stageA',0,11.7),('stageB',11.7,22.0),('stageC',22.0,31.0),('stageD',31.0,40.4),('stageE',40.4,47.8),('stageF',47.8,58.06)]
make_index('shazam',st,58.06,[],[3.6,9.0,13.5,18.2,24.0,28.5,33.5,38.8,43.0,46.6,49.5,53.0])
print('ok')
