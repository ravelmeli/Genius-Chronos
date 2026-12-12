import sys
sys.path.insert(0,'/tmp/claude-0/gen')
from libpan import *
from lib3 import L3
v=V('photonuit',('assets/beads.js','assets/abs.js','assets/cab.js','assets/wd.js'))
stage=mkstage(v)
LIB2=JSC+L3+r"""
      function hn(i, j, k) { var x = Math.sin(i * 12.9898 + j * 78.233 + k * 37.719) * 43758.5453; return x - Math.floor(x); }
      function shot(c, x, y, w, h, o) {
        c.save(); c.beginPath(); c.rect(x, y, w, h); c.clip();
        var br = o.br === undefined ? 1 : o.br, dx = o.dx || 0, dy = o.dy || 0;
        c.fillStyle = "rgb(" + Math.round(8 * br + 4) + "," + Math.round(14 * br + 6) + "," + Math.round(30 * br + 12) + ")"; c.fillRect(x, y, w, h);
        var tx = x + dx, ty = y + dy;
        if (o.blur) { c.globalAlpha = 0.35; for (var b = -2; b <= 2; b++) { scn(c, tx + b * o.blur, ty, w, h, br); } c.globalAlpha = 1; } else scn(c, tx, ty, w, h, br);
        var nz = o.noise === undefined ? 0 : o.noise, n = Math.floor(260 * nz);
        for (var q = 0; q < n; q++) { var a = hn(q, 1, o.seed || 0), b2 = hn(q, 2, o.seed || 0), v2 = hn(q, 3, o.seed || 0); c.fillStyle = v2 > 0.5 ? "rgba(255,255,255,0.75)" : "rgba(120,160,255,0.7)"; c.fillRect(x + a * w, y + b2 * h, 3, 3); }
        c.restore(); c.strokeStyle = "#3d5a99"; c.lineWidth = 3; c.strokeRect(x, y, w, h);
      }
      function scn(c, x, y, w, h, br) {
        c.fillStyle = "rgba(255,230,160," + (0.9 * br) + ")"; c.beginPath(); c.arc(x + w * 0.75, y + h * 0.25, w * 0.07, 0, 6.3); c.fill();
        c.fillStyle = "rgba(90,120,190," + (0.9 * br) + ")"; c.fillRect(x + w * 0.2, y + h * 0.55, w * 0.34, h * 0.35);
        c.beginPath(); c.moveTo(x + w * 0.16, y + h * 0.55); c.lineTo(x + w * 0.37, y + h * 0.35); c.lineTo(x + w * 0.58, y + h * 0.55); c.fill();
        c.fillStyle = "rgba(255,200,90," + (0.9 * br) + ")"; c.fillRect(x + w * 0.32, y + h * 0.65, w * 0.08, w * 0.08);
      }
      function drawHook(p, t, o) {
        var c = p.c; base(c);
        shot(c, 160, 130, 440, 360, { br: 0.35 + 0.65 * ease(seg(t, 1.0, 4.0)), noise: 0.0 });
        var m = ease(seg(t, 6.8, 7.6)); if (m > 0) { A(c, m); txt(c, "?", 380, 570, "#ffc41a", 70, "center"); R1(c); }
        upd(p);
      }
      function drawProblem(p, t, o) {
        var c = p.c; base(c);
        shot(c, 40, 120, 320, 260, { br: 0.25, noise: ease(seg(t, 12.6, 14.0)), seed: Math.floor(t * 8) });
        var a = ease(seg(t, 9.8, 10.8)); if (a > 0) { A(c, a); txt(c, "PEU DE LUMIÈRE", 200, 100, "#ffc41a", 22, "center"); R1(c); }
        var b = ease(seg(t, 14.0, 15.0)); if (b > 0) { A(c, b); txt(c, "BRUIT (GRAIN)", 200, 420, "#ff5a5a", 22, "center"); R1(c); }
        var d = ease(seg(t, 17.0, 18.0)); if (d > 0) { A(c, d); shot(c, 400, 120, 320, 260, { br: 1, blur: 6 + 4 * Math.sin(t * 6) }); txt(c, "POSE LONGUE : FLOU", 560, 420, "#ff5a5a", 22, "center"); txt(c, "(LA MAIN TREMBLE)", 560, 450, "#c7d3f0", 20, "center"); R1(c); }
        upd(p);
      }
      function drawBurst(p, t, o) {
        var c = p.c; base(c);
        var n = Math.floor(ease(seg(t, 26.0, 28.5)) * 4.99);
        var al = ease(seg(t, 34.4, 38.0));
        for (var i = 0; i < 4; i++) { if (i > n - 1 && n < 4) { if (i >= n) continue; } var ox = (i - 1.5) * 90 * (1 - al) , oy = ((i % 2) * 2 - 1) * 14 * (1 - al); var jx = (i * 37 % 23 - 11) * (1 - al); shot(c, 120 + i * 50 * (1 - al) + 120 * al, 150 + i * 30 * (1 - al) + 40 * al + jx * 0.5, 320, 260, { br: 0.4, noise: 0.5, seed: i, dx: 0 }); }
        var a = ease(seg(t, 25.9, 26.9)); if (a > 0) { A(c, a); txt(c, "PLUSIEURS PHOTOS RAPIDES", 380, 90, "#ffc41a", 24, "center"); R1(c); }
        var b = ease(seg(t, 31.7, 32.7)); if (b > 0) { A(c, b); txt(c, "JAMAIS AU MÊME ENDROIT", 380, 560, "#ff5a5a", 22, "center"); R1(c); }
        var d = ease(seg(t, 36.0, 37.0)); if (d > 0) { A(c, d); txt(c, "ALIGNÉES", 380, 590, "#38d27a", 26, "center"); R1(c); }
        upd(p);
      }
      function drawStack(p, t, o) {
        var c = p.c; base(c);
        var k = ease(seg(t, 43.8, 47.0)); var nz = 0.55 * (1 - 0.92 * k);
        shot(c, 140, 110, 480, 390, { br: 0.4 + 0.6 * k, noise: nz, seed: Math.floor(t * 8) });
        var a = ease(seg(t, 40.2, 41.2)); if (a > 0 && k < 0.05) { A(c, a); txt(c, "LE BRUIT CHANGE AU HASARD", 380, 560, "#ff5a5a", 22, "center"); R1(c); }
        if (k > 0.05) { A(c, Math.min(1, k * 2)); txt(c, "LE BRUIT SE COMPENSE", 380, 560, "#38d27a", 24, "center"); R1(c); }
        var m = ease(seg(t, 47.3, 48.3)); if (m > 0) { A(c, m); txt(c, "+ D'IMAGES = + PROPRE", 380, 595, "#ffc41a", 22, "center"); R1(c); }
        upd(p);
      }
      function drawTune(p, t, o) {
        var c = p.c; base(c);
        var k = ease(seg(t, 52.0, 54.5));
        shot(c, 40, 120, 320, 260, { br: 0.4, noise: 0.05 }); shot(c, 400, 120, 320, 260, { br: 0.4 + 0.6 * k, noise: 0.05 });
        arrow(c, 365, 250, 395, 250, "#ffc41a", 6);
        var a = ease(seg(t, 52.0, 53.0)); A(c, a); txt(c, "ZONES SOMBRES ÉCLAIRCIES", 380, 90, "#ffc41a", 22, "center"); R1(c);
        var b = ease(seg(t, 54.6, 55.6)); if (b > 0) { A(c, b); txt(c, "COULEURS AJUSTÉES", 560, 405, "#38d27a", 22, "center"); R1(c); }
        var d = ease(seg(t, 58.6, 59.6)); if (d > 0) { A(c, d); shot(c, 220, 468, 320, 135, { br: 1, blur: 8 + 3 * Math.sin(t * 5) }); txt(c, "MOUVEMENT = FLOU", 380, 454, "#ff5a5a", 22, "center"); R1(c); }
        upd(p);
      }
"""
chips=[NAME("name",0.4,8.0,"PRESQUE LA NUIT, PHOTO NETTE",'#4aa8ff'),S("c1",1.0,6.6,"TON TÉLÉPHONE A-T-IL VU AUTANT ?",Y),S("c2",6.8,8.0,"COMMENT FAIT-IL ?",R)]
stage('stageA','pa',0,8.18,"PHOTO DE NUIT",chips,pan(r"""
        drawHook(pf, t, {});"""),LIB2)
chips=[NAME("name",8.5,23.1,"D'ABORD, LE PROBLÈME",'#ffc41a'),S("c1",9.8,12.2,"TRÈS PEU DE LUMIÈRE",Y),S("c2",12.3,16.6,"AMPLIFIER CRÉE DU BRUIT",R),S("c3",16.7,23.1,"POSE LONGUE : PHOTO FLOUE",BL)]
stage('stageB','pb',8.18,23.28,"LE PROBLÈME",chips,pan(r"""
        drawProblem(pf, t, {});"""),LIB2)
chips=[NAME("name",23.6,38.0,"ENSUITE, RAFALE ET ALIGNEMENT",'#38d27a'),S("c1",25.9,31.6,"PLUSIEURS PHOTOS TRÈS VITE",Y),S("c2",31.7,34.3,"JAMAIS AU MÊME ENDROIT",R),S("c3",34.4,38.0,"LE LOGICIEL LES ALIGNE",G)]
stage('stageC','pc',23.28,38.18,"RAFALE + ALIGNEMENT",chips,pan(r"""
        drawBurst(pf, t, {});"""),LIB2)
chips=[NAME("name",38.5,50.0,"PUIS, L'EMPILEMENT",'#4aa8ff'),S("c1",40.2,43.7,"LE BRUIT CHANGE À CHAQUE IMAGE",R),S("c2",43.8,47.2,"EN COMBINANT, IL SE COMPENSE",G),S("c3",47.3,50.0,"PLUS D'IMAGES, PLUS PROPRE",Y)]
stage('stageD','pd',38.18,50.2,"L'EMPILEMENT",chips,pan(r"""
        drawStack(pf, t, {});"""),LIB2)
chips=[NAME("name",50.5,62.1,"ENFIN, LE RÉGLAGE",'#ff5a5a'),S("c1",51.9,56.3,"ZONES SOMBRES ÉCLAIRCIES",Y),S("c2",56.6,62.1,"LA LIMITE : LE MOUVEMENT",R)]
stage('stageE','pe',50.2,62.34,"LE RÉGLAGE",chips,pan(r"""
        drawTune(pf, t, {});"""),LIB2)
chips=[S("s1",62.7,67.55,"PLUSIEURS IMAGES",BL,290),S("s2",64.0,67.55,"UN ALIGNEMENT PRÉCIS",Y,370),S("s3",65.3,67.55,"UN BRUIT QUI S'ANNULE",G,450)]
body=LIGHT+BASE+LIB2+r"""
      var pf = mkCP(5.2, 4.24, PW, PH); pf.m.position.set(0, 0.25, 0); scene.add(pf.m);
      function renderAt(t) {
        if (t < T0 - 0.05 || t > T1 + 0.05) return;
        cam(t, 0, 0, 15.5, 0);
        drawHook(pf, 0, {});
        renderer.render(scene, camera);
      }
"""
final_stage(v,'stageF','pf',62.34,73.23,("LE RÉSUMÉ",67.55),("ET TOI ?",67.7),chips,65.5,67.55,(67.7,"Tu prends souvent<br>des photos de nuit<br>avec ton téléphone ?"),70.29,70.49,70.29,71.17,body)
st=[('stageA',0,8.18),('stageB',8.18,23.28),('stageC',23.28,38.18),('stageD',38.18,50.2),('stageE',50.2,62.34),('stageF',62.34,73.23)]
make_index('photonuit',st,73.23,[],[1.0,6.8,9.8,12.6,17.0,26.0,31.7,34.4,40.2,43.8,52.0,58.6,62.7,67.9])
print('ok')
