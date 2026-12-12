import sys
sys.path.insert(0,'/tmp/claude-0/gen')
from libpan import *
from lib3 import L3
v=V('f1',('assets/beads.js','assets/abs.js','assets/cab.js','assets/wd.js'))
stage=mkstage(v)
LIB2=JSC+L3+r"""
      function drawHook(p, t, o) {
        var c = p.c; base(c); c.fillStyle = "#101c38"; c.fillRect(20, 80, 720, 70); c.fillStyle = "#3d5a99"; c.fillRect(20, 150, 720, 10);
        var a = ease(seg(t, 0.8, 1.6)); A(c, a); car(c, 380, 230 + 4 * Math.sin(t * 6), 1.5, "#e8503a", true); R1(c);
        var q = ease(seg(t, 3.8, 4.4)); if (q > 0) { A(c, q); txt(c, "?", 380, 560, "#ffc41a", 110, "center"); R1(c); }
        upd(p);
      }
      function drawWing(p, t, o) {
        var c = p.c; base(c); car(c, 380, 400, 1.7, "#e8503a", false);
        var w = ease(seg(t, 9.0, 9.8)); if (w > 0) { A(c, w); c.strokeStyle = "#ffc41a"; c.lineWidth = 10; c.beginPath(); c.moveTo(150, 320); c.quadraticCurveTo(200, 300, 260, 340); c.stroke(); txt(c, "AILE", 120, 290, "#ffc41a", 22); R1(c); }
        var s = ease(seg(t, 11.7, 12.4)); if (s > 0) { A(c, s); c.strokeStyle = "#8fb8ff"; c.lineWidth = 4; for (var i = 0; i < 4; i++) { c.beginPath(); c.moveTo(30, 260 + i * 16); c.quadraticCurveTo(140, 250 + i * 16, 200, 210 + i * 10); c.lineTo(250, 160 + i * 8); c.stroke(); } arrow(c, 180, 330, 250, 190, "#8fb8ff", 6); txt(c, "AIR DÉVIÉ VERS LE HAUT", 380, 110, "#8fb8ff", 26, "center"); R1(c); }
        var d = ease(seg(t, 13.6, 14.4)); if (d > 0) { A(c, d); arrow(c, 190, 240, 190, 340, "#38d27a", 14); R1(c); }
        var e = ease(seg(t, 15.1, 15.9)); if (e > 0) { A(c, e); txt(c, "APPUI", 380, 570, "#38d27a", 52, "center"); R1(c); }
        upd(p);
      }
      function drawFloor(p, t, o) {
        var c = p.c; base(c); c.fillStyle = "#3d5a99"; c.fillRect(20, 480, 720, 20); car(c, 380, 420, 1.7, "#e8503a", false);
        var f = ease(seg(t, 18.9, 19.7)); if (f > 0) { A(c, f); c.fillStyle = "rgba(74,168,255,0.2)"; c.fillRect(20, 440, 720, 40); for (var i = 0; i < 6; i++) { var ph = ((t * 1.4 + i / 6) % 1); dot(c, 30 + ph * 700, 460, 6, "#8fb8ff"); } txt(c, "TUNNELS SOUS LA VOITURE", 380, 540, "#8fb8ff", 26, "center"); R1(c); }
        var p2 = ease(seg(t, 22.6, 23.4)); if (p2 > 0) { A(c, p2); txt(c, "AIR + RAPIDE  →  PRESSION + BASSE", 380, 100, "#ffc41a", 28, "center"); R1(c); }
        var s = ease(seg(t, 25.0, 25.8)); if (s > 0) { A(c, s); c.fillStyle = "rgba(74,168,255,0.45)"; c.fillRect(20, 440, 720, 40); for (var i = 0; i < 3; i++) arrow(c, 250 + i * 130, 380, 250 + i * 130, 455, "#38d27a", 10); R1(c); }
        var g = ease(seg(t, 28.3, 29.1)); if (g > 0) { A(c, g); txt(c, "EFFET DE SOL", 380, 590, "#38d27a", 44, "center"); R1(c); }
        upd(p);
      }
      function drawSpeed(p, t, o) {
        var c = p.c; base(c);
        c.strokeStyle = "#3d5a99"; c.lineWidth = 4; c.beginPath(); c.moveTo(80, 60); c.lineTo(80, 500); c.lineTo(700, 500); c.stroke(); txt(c, "APPUI", 80, 45, "#c7d3f0", 22); txt(c, "VITESSE", 700, 540, "#c7d3f0", 22, "right");
        var g = seg(t, 31.0, 36.0); c.strokeStyle = "#38d27a"; c.lineWidth = 8; c.beginPath(); for (var i = 0; i <= 40; i++) { var q = i / 40; if (q > g) break; var x = 80 + q * 620, y = 500 - 420 * q * q; if (i == 0) c.moveTo(x, y); else c.lineTo(x, y); } c.stroke();
        var w = ease(seg(t, 36.9, 37.7)); if (w > 0) { A(c, w); c.strokeStyle = "#ffc41a"; c.lineWidth = 3; c.setLineDash([10, 8]); c.beginPath(); c.moveTo(80, 330); c.lineTo(700, 330); c.stroke(); c.setLineDash([]); txt(c, "POIDS DE LA VOITURE", 90, 315, "#ffc41a", 22); dot(c, 80 + 620 * Math.sqrt(170 / 420), 330, 12, "#ff4d4d"); R1(c); }
        var m = ease(seg(t, 40.2, 41.0)); if (m > 0) { A(c, m); c.fillStyle = "#0e1c36"; c.fillRect(30, 20, 700, 590); c.strokeStyle = "#e4e8f2"; c.lineWidth = 60; c.beginPath(); c.arc(130, 540, 260, 4.7, 6.28); c.stroke(); c.strokeStyle = "#3d5a99"; c.lineWidth = 4; c.setLineDash([12, 12]); c.stroke(); c.setLineDash([]); var k = seg(t, 41.0, 44.0), an = 4.7 + k * 1.5; car(c, 130 + 260 * Math.cos(an), 540 + 260 * Math.sin(an), 0.5, "#e8503a", false); txt(c, "VIRAGES TRÈS RAPIDES", 380, 590, "#38d27a", 30, "center"); R1(c); }
        upd(p);
      }
      function drawDrag(p, t, o) {
        var c = p.c; base(c); car(c, 330, 330, 1.7, "#e8503a", false);
        var a = ease(seg(t, 45.9, 46.6)); if (a > 0) { A(c, a); txt(c, "L'APPUI A UN COÛT", 380, 100, "#ffc41a", 34, "center"); R1(c); }
        var d = ease(seg(t, 47.5, 48.3)); if (d > 0) { A(c, d); for (var i = 0; i < 3; i++) arrow(c, 560, 280 + i * 40, 680, 280 + i * 40, "#ff5a5a", 8); txt(c, "TRAÎNÉE", 620, 420, "#ff5a5a", 30, "center"); R1(c); }
        var s = ease(seg(t, 50.4, 51.2)); if (s > 0) { A(c, s); c.fillStyle = "#101c38"; rr(c, 90, 500, 580, 36, 18); c.fill(); var kx = 90 + 540 * (0.5 + 0.4 * Math.sin((t - 50.4) * 1.2)); dot(c, kx, 518, 20, "#38d27a"); txt(c, "APPUI", 90, 570, "#c7d3f0", 22); txt(c, "TRAÎNÉE", 670, 570, "#c7d3f0", 22, "right"); R1(c); }
        upd(p);
      }
      function drawCeil(p, t, o) {
        var c = p.c; base(c); c.fillStyle = "#101c38"; c.fillRect(20, 100, 720, 60); c.fillStyle = "#3d5a99"; c.fillRect(20, 160, 720, 10);
        var k = ease(seg(t, 56.4, 59.4)); car(c, 150 + 400 * k, 420 - 190 * k, 1.5, "#e8503a", k > 0.6); 
        var g = ease(seg(t, 57.0, 57.8)); if (g > 0) { A(c, g); c.fillStyle = "#101c38"; rr(c, 90, 540, 580, 30, 15); c.fill(); c.fillStyle = "#ffc41a"; rr(c, 90, 540, 580 * k, 30, 15); c.fill(); txt(c, "VITESSE", 90, 535, "#c7d3f0", 22); R1(c); }
        upd(p);
      }
"""
chips=[NAME("name",0.4,7.5,"UNE F1 AU PLAFOND ?",'#e8503a'),S("c1",0.7,3.3,"EN THÉORIE, ELLE POURRAIT",Y),S("c2",3.7,7.5,"PLAQUÉE AU SOL AUSSI FORT",BL)]
stage('stageA','fa',0,7.54,"FORMULE 1",chips,pan(r"""
        drawHook(pf, t, {});"""),LIB2)
chips=[NAME("name",7.9,17.3,"D'ABORD, L'AILE",'#ffc41a'),S("c1",8.7,11.5,"COMME UNE AILE D'AVION, À L'ENVERS",BL),S("c2",11.7,15.0,"L'AIR EST DÉVIÉ VERS LE HAUT",G),S("c3",15.1,17.3,"CETTE FORCE : L'APPUI",Y)]
stage('stageB','fb',7.54,17.46,"L'AILE",chips,pan(r"""
        drawWing(pf, t, {});"""),LIB2)
chips=[NAME("name",17.8,29.9,"ENSUITE, LE FOND DE LA VOITURE",'#4aa8ff'),S("c1",18.7,22.3,"L'AIR EST ACCÉLÉRÉ SOUS LA VOITURE",BL),S("c2",22.4,24.8,"AIR PLUS RAPIDE = PRESSION PLUS BASSE",Y),S("c3",24.9,28.0,"LA VOITURE EST ASPIRÉE VERS LA PISTE",G),S("c4",28.1,29.9,"C'EST L'EFFET DE SOL",R)]
stage('stageC','fc',17.46,29.98,"LE FOND",chips,pan(r"""
        drawFloor(pf, t, {});"""),LIB2)
chips=[NAME("name",30.3,44.7,"PUIS, LA VITESSE",'#38d27a'),S("c1",31.0,33.0,"L'APPUI AUGMENTE AVEC LA VITESSE",Y),S("c2",33.1,36.8,"PLUS DE VITESSE, PLUS D'ADHÉRENCE",BL),S("c3",36.9,40.0,"APPUI > POIDS À GRANDE VITESSE",R),S("c4",40.2,44.7,"DES VIRAGES TRÈS RAPIDES",G)]
stage('stageD','fd',29.98,44.78,"LA VITESSE",chips,pan(r"""
        drawSpeed(pf, t, {});"""),LIB2)
chips=[NAME("name",45.1,55.7,"ENFIN, LE PRIX À PAYER",'#ff5a5a'),S("c1",45.9,47.5,"L'APPUI A UN COÛT",Y),S("c2",47.6,50.3,"LA TRAÎNÉE FREINE LA VOITURE",R),S("c3",50.4,55.7,"UN COMPROMIS : DES AILES RÉGLABLES",G)]
stage('stageE','fe',44.78,55.8,"LE PRIX",chips,pan(r"""
        drawDrag(pf, t, {});"""),LIB2)
chips=[NAME("name",56.1,60.5,"ALORS, LE PLAFOND ?",'#ffc41a'),S("c1",57.6,60.5,"EN THÉORIE OUI : ASSEZ VITE",G)]
stage('stageF','ff',55.8,60.62,"LE PLAFOND",chips,pan(r"""
        drawCeil(pf, t, {});"""),LIB2)
chips=[S("s1",61.0,66.5,"UNE AILE INVERSÉE",BL,290),S("s2",62.2,66.5,"UN FOND QUI ASPIRE",Y,370),S("s3",63.3,66.5,"UN APPUI QUI GRANDIT AVEC LA VITESSE",G,450)]
body=LIGHT+BASE+LIB2+r"""
      var pf = mkCP(5.2, 4.24, PW, PH); pf.m.position.set(0, 0.25, 0); scene.add(pf.m);
      function renderAt(t) {
        if (t < T0 - 0.05 || t > T1 + 0.05) return;
        cam(t, 0, 0, 15.5, 0);
        drawCeil(pf, 0, {});
        renderer.render(scene, camera);
      }
"""
final_stage(v,'stageG','fg',60.62,72.27,("LE RÉSUMÉ",66.51),("ET TOI ?",66.66),chips,64.2,66.51,(66.66,"Tu aurais cru qu'une voiture<br>pouvait être aspirée<br>vers le sol ?"),67.4,67.6,69.87,70.79,body)
st=[('stageA',0,7.54),('stageB',7.54,17.46),('stageC',17.46,29.98),('stageD',29.98,44.78),('stageE',44.78,55.8),('stageF',55.8,60.62),('stageG',60.62,72.27)]
make_index('f1',st,72.27,[],[0.8,3.8,9.0,11.7,15.1,18.9,22.6,25.0,31.0,36.9,40.2,45.9,47.5,50.4,57.0,61.0,66.7])
print('ok')
