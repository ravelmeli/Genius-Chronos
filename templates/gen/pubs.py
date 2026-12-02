import sys
sys.path.insert(0,'/tmp/claude-0/gen')
from lib_common import *
v=V('pubs',('assets/beads.js','assets/abs.js','assets/cab.js','assets/wd.js'))
stage=mkstage(v)
LIB2=r"""
      function win(w, h, pw, ph, title, fn) { var p = mkCP(w, h, pw, ph), c = p.c; c.fillStyle = "#0e1628"; rr(c, 4, 4, pw - 8, ph - 8, 26); c.fill(); c.strokeStyle = "#3d5a99"; c.lineWidth = 6; c.stroke(); c.fillStyle = "#1b2c52"; rr(c, 4, 4, pw - 8, 56, 26); c.fill(); c.fillStyle = "#ff5f57"; c.beginPath(); c.arc(40, 32, 9, 0, 6.3); c.fill(); c.fillStyle = "#febc2e"; c.beginPath(); c.arc(70, 32, 9, 0, 6.3); c.fill(); c.fillStyle = "#28c840"; c.beginPath(); c.arc(100, 32, 9, 0, 6.3); c.fill(); c.fillStyle = "#c7d3f0"; c.font = "700 28px monospace"; c.textAlign = "right"; c.fillText(title, pw - 30, 42); c.textAlign = "left"; if (fn) fn(c, pw, ph); upd(p); return p.m; }
      function shoe(c, x, y, s, col) { c.fillStyle = col; c.beginPath(); c.moveTo(x, y); c.lineTo(x + 0.35 * s, y); c.lineTo(x + 0.45 * s, y + 0.25 * s); c.lineTo(x + 0.95 * s, y + 0.38 * s); c.lineTo(x + s, y + 0.62 * s); c.lineTo(x, y + 0.62 * s); c.closePath(); c.fill(); c.fillStyle = "#e4e8f2"; c.fillRect(x, y + 0.62 * s, s, 0.1 * s); c.strokeStyle = "#fff"; c.lineWidth = 3; for (var i = 0; i < 3; i++) { c.beginPath(); c.moveTo(x + 0.5 * s + i * 0.1 * s, y + 0.26 * s + i * 0.03 * s); c.lineTo(x + 0.46 * s + i * 0.1 * s, y + 0.4 * s); c.stroke(); } }
      function ck(txt, col) { return mkLabel(txt, col || "#c98a3c", "#2a1600", 1.7); }
      function pop(m, a) { m.visible = a > 0.01; m.scale.setScalar(Math.max(0.01, a)); }
"""
NAME=lambda n,a,b,t,col:(n,a,b,t,'neon',290,col)
S=lambda n,a,b,t,col,top=370:(n,a,b,t,'s',top,col)
# A
chips=[NAME("name",0.4,11.5,"COMMENT UNE PUB TE SUIT",'#4aa8ff'),S("c1",1.0,4.6,"CHAUSSURES VUES SUR UN SITE",Y),S("c2",4.7,7.2,"LA MÊME PAIRE EN PUB",R),S("c3",7.3,9.0,"COMMENT TE SUIT-ELLE ?",BL),S("c4",9.1,11.5,"GRÂCE AUX COOKIES",G)]
stage('stageA','pa',0,11.7,"LES CHAUSSURES",chips,r"""
      var w1 = win(3.4, 1.9, 680, 380, "SITE A", function (c) { shoe(c, 90, 110, 260, "#e8503a"); c.fillStyle = "#c7d3f0"; c.font = "700 36px monospace"; c.fillText("CHAUSSURES", 400, 190); c.fillStyle = "#38d27a"; c.fillRect(400, 220, 200, 50); });
      var w2 = win(3.4, 1.9, 680, 380, "SITE B", function (c) { c.fillStyle = "#c7d3f0"; c.font = "700 30px monospace"; c.fillText("ARTICLE DU JOUR", 40, 110); c.fillStyle = "#26365e"; c.fillRect(40, 130, 330, 18); c.fillRect(40, 160, 300, 18); c.fillRect(40, 190, 320, 18); c.fillStyle = "#1a2646"; rr(c, 400, 90, 240, 250, 14); c.fill(); shoe(c, 420, 140, 200, "#e8503a"); c.fillStyle = "#ffc41a"; c.font = "700 26px monospace"; c.fillText("PUB", 560, 125); });
      w1.position.set(0, 0.95, 0); w2.position.set(0, -1.35, 0); scene.add(w1); scene.add(w2);
      var ring = new THREE.Mesh(new THREE.RingGeometry(0.7, 0.76, 32), new THREE.MeshBasicMaterial({ color: 0xff4d4d, transparent: true, opacity: 0 })); ring.position.set(1.0, -1.2, 0.1); scene.add(ring);
      var q = mkLabel("?", "#ffc41a", "#1a1400", 0.7); q.position.set(-1.8, -0.2, 0.3); scene.add(q);
      var CK = []; for (var i = 0; i < 3; i++) { var m = ck("COOKIE"); m.scale.setScalar(0.5); scene.add(m); CK.push(m); }
      function renderAt(t) {
        if (t > T1 + 0.05) return;
        cam(t, 0, 0, 15.5, 0);
        pop(w1, ease(seg(t, 0.4, 0.9))); pop(w2, ease(seg(t, 3.2, 3.7)));
        ring.material.opacity = ease(seg(t, 5.0, 5.4)) * (1 - ease(seg(t, 7.0, 7.4))); ring.scale.setScalar(1 + 0.12 * Math.sin(t * 6));
        pop(q, ease(seg(t, 7.4, 7.9)) * (1 - ease(seg(t, 9.2, 9.5))));
        CK.forEach(function (m, i) { var u = seg(t, 10.4 + i * 0.3, 11.5 + i * 0.1); m.visible = u > 0 && u < 1; m.position.set(lerp(-1.0, 1.2, u) + 0.3 * i, lerp(0.8, -1.2, u), 0.5); });
        renderer.render(scene, camera);
      }
""",LIB2)
# B
chips=[NAME("name",12.1,21.1,"D'ABORD, LE COOKIE",'#ffc41a'),S("c1",13.4,17.2,"UN PETIT FICHIER DANS TON NAVIGATEUR",Y),S("c2",17.4,21.1,"UN IDENTIFIANT : UN CODE UNIQUE",BL)]
stage('stageB','pb',11.7,21.3,"LE COOKIE",chips,r"""
      var site = win(3.0, 1.4, 600, 280, "SITE", function (c) { c.fillStyle = "#c7d3f0"; c.font = "700 34px monospace"; c.fillText("TU VISITES", 40, 140); c.fillStyle = "#26365e"; c.fillRect(40, 170, 500, 18); c.fillRect(40, 205, 420, 18); });
      var br = win(3.4, 2.0, 680, 400, "TON NAVIGATEUR", function (c) { c.fillStyle = "#1a2646"; rr(c, 40, 100, 600, 240, 16); c.fill(); });
      site.position.set(0, 1.5, 0); br.position.set(0, -0.9, 0); scene.add(site); scene.add(br);
      var cookie = ck("COOKIE"); cookie.scale.setScalar(0.9); scene.add(cookie);
      var idc = mkLabel("ID 7F3A-92C1", "#38d6ff", "#03242c", 2.4); idc.position.set(0, -1.0, 0.3); scene.add(idc);
      var cod = mkLabel("CODE UNIQUE", "#ffc41a", "#1a1400", 1.8); cod.position.set(0, -2.15, 0.3); scene.add(cod);
      function renderAt(t) {
        if (t < T0 - 0.05 || t > T1 + 0.05) return;
        cam(t, 0, 0, 15.5, 0);
        var u = ease(seg(t, 14.7, 16.4)); cookie.visible = t > 14.4 && t < 17.0; cookie.position.set(0, lerp(1.2, -0.7, u), 0.4);
        pop(idc, ease(seg(t, 17.5, 18.0))); pop(cod, ease(seg(t, 19.8, 20.3)));
        renderer.render(scene, camera);
      }
""",LIB2)
# C
chips=[NAME("name",21.7,32.8,"LES RÉGIES PUBLICITAIRES",'#4aa8ff'),S("c1",22.9,27.2,"LES MÊMES ENTREPRISES DE PUB",Y),S("c2",27.4,30.8,"ELLE DÉPOSE SON PROPRE COOKIE",G),S("c3",30.9,32.8,"OU LIT CELUI DÉJÀ MIS",BL)]
stage('stageC','pc',21.3,32.9,"LES RÉGIES",chips,r"""
      var S3 = []; for (var i = 0; i < 3; i++) { var s = win(1.65, 1.15, 360, 250, "SITE " + "ABC".charAt(i), function (c) { c.fillStyle = "#26365e"; c.fillRect(30, 110, 260, 14); c.fillRect(30, 140, 220, 14); c.fillStyle = "#ffc41a"; c.fillRect(220, 170, 110, 60); }); s.position.set(-1.75 + i * 1.75, 1.3, 0); scene.add(s); S3.push(s); }
      var reg = mkLabel("RÉGIE PUB", "#ff5a5a", "#2a0000", 2.2); reg.position.set(0, -0.35, 0.2); scene.add(reg);
      var BM = []; for (var i = 0; i < 3; i++) { var b = HF.makeBeam(0xffc41a); scene.add(b); BM.push(b); }
      var oc = ck("COOKIE PUB", "#ff9a3c"); oc.position.set(0, -1.7, 0.3); scene.add(oc);
      var rd = new THREE.Mesh(new THREE.RingGeometry(0.62, 0.7, 32), new THREE.MeshBasicMaterial({ color: 0x4aa8ff, transparent: true, opacity: 0 })); rd.position.set(0, -1.7, 0.4); scene.add(rd);
      function renderAt(t) {
        if (t < T0 - 0.05 || t > T1 + 0.05) return;
        cam(t, 0, 0, 15.5, 0);
        S3.forEach(function (s, i) { pop(s, ease(seg(t, 22.4 + i * 0.5, 22.9 + i * 0.5))); });
        pop(reg, ease(seg(t, 26.2, 26.7)));
        for (var i = 0; i < 3; i++) { var a = ease(seg(t, 26.8 + i * 0.3, 27.4 + i * 0.3)); HF.setBeam(BM[i], new THREE.Vector3(-1.75 + i * 1.75, 0.8, 0.1), new THREE.Vector3(0, -0.1, 0.1), 0.02, 0.7 * a); }
        pop(oc, ease(seg(t, 28.7, 29.2))); rd.material.opacity = ease(seg(t, 31.0, 31.4)) * (0.6 + 0.4 * Math.sin(t * 7)); rd.scale.setScalar(1.0 + 0.1 * Math.sin(t * 5));
        renderer.render(scene, camera);
      }
""",LIB2)
# D
chips=[NAME("name",33.2,40.9,"RÉSULTAT",'#38d27a'),S("c1",33.9,36.6,"LE MÊME IDENTIFIANT TE SUIT",Y),S("c2",36.8,39.0,"C'EST LE MÊME NAVIGATEUR",BL),S("c3",39.1,40.9,"CHAUSSURES, PUIS CETTE PAGE",G)]
stage('stageD','pd',32.9,41.0,"LE MÊME ID",chips,r"""
      var wa = win(1.9, 1.35, 380, 270, "SITE A", function (c) { shoe(c, 100, 110, 170, "#e8503a"); });
      var wb = win(1.9, 1.35, 380, 270, "SITE B", function (c) { c.fillStyle = "#26365e"; c.fillRect(30, 110, 300, 14); c.fillRect(30, 140, 260, 14); });
      wa.position.set(-1.6, 1.1, 0); wb.position.set(1.6, 1.1, 0); scene.add(wa); scene.add(wb);
      var ia = mkLabel("ID 7F3A-92C1", "#38d6ff", "#03242c", 1.45), ib = mkLabel("ID 7F3A-92C1", "#38d6ff", "#03242c", 1.45); ia.position.set(-1.75, -0.1, 0.3); ib.position.set(1.75, -0.1, 0.3); scene.add(ia); scene.add(ib);
      var reg = mkLabel("RÉGIE PUB", "#ff5a5a", "#2a0000", 2.2); reg.position.set(0, -1.7, 0.2); scene.add(reg);
      var bm = HF.makeBeam(0x38d27a); scene.add(bm); var b1 = HF.makeBeam(0x38d27a), b2 = HF.makeBeam(0x38d27a); scene.add(b1); scene.add(b2);
      var same = mkLabel("=", "#38d27a", "#04230f", 0.6); same.position.set(0, -0.1, 0.4); scene.add(same);
      function renderAt(t) {
        if (t < T0 - 0.05 || t > T1 + 0.05) return;
        cam(t, 0, 0, 15.5, 0);
        pop(wa, ease(seg(t, 33.3, 33.8))); pop(wb, ease(seg(t, 34.4, 34.9))); pop(ia, ease(seg(t, 33.9, 34.4))); pop(ib, ease(seg(t, 35.0, 35.5)));
        var u = ease(seg(t, 35.4, 36.4)); HF.setBeam(bm, new THREE.Vector3(-1.0, -0.1, 0.2), new THREE.Vector3(-1.0 + 2.0 * u, -0.1, 0.2), 0.03, 0.8 * u);
        pop(same, ease(seg(t, 37.4, 37.9)));
        var r = ease(seg(t, 37.8, 38.5)); HF.setBeam(b1, new THREE.Vector3(-1.6, -0.5, 0.2), new THREE.Vector3(-0.4, -1.4, 0.2), 0.02, 0.8 * r); HF.setBeam(b2, new THREE.Vector3(1.6, -0.5, 0.2), new THREE.Vector3(0.4, -1.4, 0.2), 0.02, 0.8 * r);
        pop(reg, ease(seg(t, 37.6, 38.1)));
        renderer.render(scene, camera);
      }
""",LIB2)
# E profil
chips=[NAME("name",41.3,48.0,"LE PROFIL",'#ffc41a'),S("c1",42.1,43.9,"UN PROFIL SE CONSTRUIT",Y),S("c2",43.95,45.9,"TES CENTRES D'INTÉRÊT, TES HABITUDES",BL),S("c3",46.0,48.0,"ELLE CHOISIT LES PUBS",G)]
stage('stageE','pe',41.0,48.0,"LE PROFIL",chips,r"""
      var pf = mkCP(3.5, 3.4, 700, 680); pf.m.position.set(0, 0.0, 0); scene.add(pf.m);
      var ROWS = [["PROFIL", 42.2, "#c7d3f0", 0], ["CENTRES D'INTÉRÊT", 43.7, "#4aa8ff", 0.8], ["HABITUDES", 44.9, "#ffc41a", 0.6], ["PUBS CHOISIES", 46.4, "#38d27a", 0.9]];
      function draw(t) { var c = pf.c; c.clearRect(0, 0, 700, 680); c.fillStyle = "#0e1628"; rr(c, 4, 4, 692, 672, 30); c.fill(); c.strokeStyle = "#3d5a99"; c.lineWidth = 6; c.stroke(); c.fillStyle = "#38d6ff"; c.beginPath(); c.arc(120, 120, 50, 0, 6.3); c.fill(); c.font = "700 34px monospace"; c.fillStyle = "#e4e8f2"; c.fillText("ID 7F3A-92C1", 200, 130);
        for (var i = 1; i < 4; i++) { var r = ROWS[i], a = ease(seg(t, r[1], r[1] + 0.7)); if (a <= 0) continue; var y = 230 + (i - 1) * 140; c.globalAlpha = a; c.fillStyle = r[2]; c.font = "700 30px monospace"; c.fillText(r[0], 50, y); c.fillStyle = "#1c2a4a"; rr(c, 50, y + 20, 600, 34, 12); c.fill(); c.fillStyle = r[2]; rr(c, 50, y + 20, 600 * r[3] * a, 34, 12); c.fill(); c.globalAlpha = 1; } upd(pf); }
      function renderAt(t) {
        if (t < T0 - 0.05 || t > T1 + 0.05) return;
        cam(t, 0, 0, 15.5, 0);
        draw(t); pop(pf.m, ease(seg(t, 41.5, 42.0)));
        renderer.render(scene, camera);
      }
""",LIB2)
# F limiter
chips=[NAME("name",48.3,55.2,"TU PEUX LIMITER ÇA",'#38d27a'),S("c1",49.7,51.3,"REFUSER LES COOKIES",Y),S("c2",51.4,53.3,"LES SUPPRIMER",BL),S("c3",53.4,55.2,"NAVIGATEURS QUI BLOQUENT",G)]
stage('stageF','pf',48.0,55.3,"TES OPTIONS",chips,r"""
      var pf = mkCP(3.5, 3.0, 700, 600); pf.m.position.set(0, 0, 0); scene.add(pf.m);
      var T = [["REFUSER LES COOKIES", 50.0], ["LES SUPPRIMER", 51.6], ["NAVIGATEUR QUI BLOQUE", 53.6]];
      function draw(t) { var c = pf.c; c.clearRect(0, 0, 700, 600); c.fillStyle = "#0e1628"; rr(c, 4, 4, 692, 592, 30); c.fill(); c.strokeStyle = "#3d5a99"; c.lineWidth = 6; c.stroke();
        for (var i = 0; i < 3; i++) { var y = 90 + i * 170, a = ease(seg(t, T[i][1], T[i][1] + 0.4)); c.fillStyle = "#e4e8f2"; c.font = "700 32px monospace"; c.fillText(T[i][0], 40, y + 20); c.fillStyle = a > 0.5 ? "#28b865" : "#46506b"; rr(c, 480, y - 25, 170, 80, 40); c.fill(); c.fillStyle = "#fff"; c.beginPath(); c.arc(520 + 90 * a, y + 15, 30, 0, 6.3); c.fill(); } upd(pf); }
      function renderAt(t) {
        if (t < T0 - 0.05 || t > T1 + 0.05) return;
        cam(t, 0, 0, 15.5, 0);
        draw(t); pop(pf.m, ease(seg(t, 48.4, 48.9)));
        renderer.render(scene, camera);
      }
""",LIB2)
# G
chips=[S("s1",55.9,61.2,"UN IDENTIFIANT UNIQUE",BL,290),S("s2",57.1,61.2,"DES COOKIES PARTAGÉS",Y,370),S("s3",58.4,61.2,"UN PROFIL QUI SE CONSTRUIT",G,450)]
body=LIGHT+BASE+LIB2+r"""
      var br = win(3.4, 1.9, 680, 380, "TON NAVIGATEUR", function (c) { c.fillStyle = "#1a2646"; rr(c, 40, 100, 600, 240, 16); c.fill(); }); br.position.set(0, 0.2, 0); scene.add(br);
      var CK = []; for (var i = 0; i < 5; i++) { var m = ck("COOKIE"); m.scale.setScalar(0.55); scene.add(m); CK.push(m); }
      function renderAt(t) {
        if (t < T0 - 0.05 || t > T1 + 0.05) return;
        cam(t, 0, 0, 15.5, 0);
        CK.forEach(function (m, i) { var a = t * 0.8 + i * 1.256; m.position.set(Math.cos(a) * 2.0, Math.sin(a) * 1.3 + 0.2, 0.6); });
        renderer.render(scene, camera);
      }
"""
final_stage(v,'stageG','pg',55.2,67.16,("LE RÉSUMÉ",61.3),("ET TOI ?",61.4),chips,59.9,61.3,(61.3,"Tu refuses les<br>cookies ou tu<br>acceptes tout ?"),62.0,62.2,64.1,64.9,body)
st=[('stageA',0,11.7),('stageB',11.7,21.3),('stageC',21.3,32.9),('stageD',32.9,41.0),('stageE',41.0,48.0),('stageF',48.0,55.2),('stageG',55.2,67.16)]
make_index('pubs',st,67.16,[],[3.2,6.0,10.4,14.6,17.5,22.5,28.7,34.8,37.5,43.7,50.0,53.6,56.5,61.4])
print('ok')
