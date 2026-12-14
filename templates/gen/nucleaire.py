import sys
sys.path.insert(0,'/tmp/claude-0/gen')
from libpan import *
from lib3 import L3
v=V('nucleaire',('assets/beads.js','assets/abs.js','assets/cab.js','assets/wd.js'))
stage=mkstage(v)
LIB2=JSC+L3+r"""
      function nuc(c, x, y, r, col) { c.fillStyle = col; for (var i = 0; i < 9; i++) { var a = i * 2.4, d = r * 0.55 * Math.sqrt(i / 9) * 1.5; c.beginPath(); c.arc(x + d * Math.cos(a), y + d * Math.sin(a), r * 0.34, 0, 6.3); c.fill(); } }
      function neu(c, x, y) { c.fillStyle = "#ffc41a"; c.beginPath(); c.arc(x, y, 8, 0, 6.3); c.fill(); }
      function tower(c, x, y, w, h, col) { c.fillStyle = col; c.beginPath(); c.moveTo(x - w / 2, y + h); c.quadraticCurveTo(x - w * 0.2, y + h * 0.5, x - w * 0.32, y); c.lineTo(x + w * 0.32, y); c.quadraticCurveTo(x + w * 0.2, y + h * 0.5, x + w / 2, y + h); c.closePath(); c.fill(); }
      function turbine(c, x, y, r, ph) { c.strokeStyle = "#c7d3f0"; c.lineWidth = 6; for (var i = 0; i < 4; i++) { var a = ph + i * 1.5708; c.beginPath(); c.moveTo(x, y); c.lineTo(x + r * Math.cos(a), y + r * Math.sin(a)); c.stroke(); } c.beginPath(); c.arc(x, y, r, 0, 6.3); c.stroke(); }
      function drawHook(p, t, o) {
        var c = p.c; base(c); tower(c, 230, 220, 190, 330, "#8aa0d8"); tower(c, 480, 250, 170, 300, "#6f86c2"); c.fillStyle = "#3d5a99"; c.fillRect(580, 400, 140, 150);
        var s = ease(seg(t, 0.8, 2.0)); c.fillStyle = "rgba(255,255,255," + (0.5 * s) + ")"; for (var i = 0; i < 4; i++) { c.beginPath(); c.arc(230 + Math.sin(t + i) * 12, 190 - i * 36 - (t * 20 % 36), 22 + i * 4, 0, 6.3); c.fill(); }
        var m = ease(seg(t, 6.4, 7.4)); if (m > 0) { A(c, m); txt(c, "?", 380, 110, "#ffc41a", 90, "center"); R1(c); }
        var e = ease(seg(t, 3.0, 4.0)); if (e > 0) { A(c, e); txt(c, "TOUT REVIENT À CHAUFFER DE L'EAU", 380, 600, "#4aa8ff", 24, "center"); R1(c); }
        upd(p);
      }
      function drawFission(p, t, o) {
        var c = p.c; base(c);
        var k = ease(seg(t, 12.2, 14.0)); var sp = ease(seg(t, 14.0, 15.4));
        if (sp < 1) nuc(c, 380 + 0 * sp, 330, 70, "#ff8a2a");
        if (sp > 0) { A(c, sp); nuc(c, 380 - 110 * sp, 330 - 40 * sp, 50, "#ff8a2a"); nuc(c, 380 + 110 * sp, 330 + 40 * sp, 50, "#ff8a2a"); R1(c); }
        if (k < 1 && t > 11.6) { var nx = 60 + 270 * k; neu(c, nx, 330); } 
        var a = ease(seg(t, 11.6, 12.6)); if (a > 0) { A(c, a); txt(c, "NOYAU D'URANIUM", 380, 200, "#c7d3f0", 24, "center"); txt(c, "NEUTRON", 110, 290, "#ffc41a", 22, "center"); R1(c); }
        var ch = ease(seg(t, 16.7, 18.0)); if (ch > 0) { A(c, ch); for (var i = 0; i < 5; i++) { var q = (t * 0.6 + i / 5) % 1; dot(c, 380 + (i - 2) * 50, 330 - 20 - 140 * q, 8, "rgba(255,138,42," + (1 - q) + ")"); } txt(c, "BEAUCOUP DE CHALEUR", 380, 520, "#ff8a2a", 26, "center"); R1(c); }
        var n2 = ease(seg(t, 18.2, 19.4)); if (n2 > 0) { A(c, n2); neu(c, 600, 250); neu(c, 640, 400); txt(c, "+ D'AUTRES NEUTRONS", 560, 470, "#ffc41a", 22, "center"); R1(c); }
        upd(p);
      }
      function drawChain(p, t, o) {
        var c = p.c; base(c);
        var rods = ease(seg(t, 26.5, 27.5)); var dn = ease(seg(t, 29.6, 31.0)) - ease(seg(t, 32.0, 33.0));
        var rate = 1 - 0.85 * dn;
        for (var r = 0; r < 4; r++) for (var q = 0; q < 6; q++) { var x = 130 + q * 100, y = 170 + r * 100; var th = (q + r * 0.5) * 0.9; var on = ease(seg(t, 22.9 + th * 0.35, 23.5 + th * 0.35)); var colr = on > 0 ? (dn > 0.5 ? "#8aa0d8" : "#ff8a2a") : "#8aa0d8"; nuc(c, x, y, 30, colr); }
        if (t > 22.6) for (var i = 0; i < 10; i++) { var ph = ((t * 1.2 + i * 0.11) % 1); var x = 100 + (i * 53) % 520 + 80 * ph, y = 150 + ((i * 71) % 340) + 30 * ph; neu(c, x, y); c.globalAlpha = 1; }
        if (rods > 0) { for (var k = 0; k < 3; k++) { var X = 180 + k * 200; var yy = 70 + rods * 0 - 0 + dn * 300; c.fillStyle = "#c7d3f0"; rr(c, X - 12, -230 + yy + 0, 24, 330 + 0, 6); c.fill(); } c.fillStyle = "#1d2a4d"; rr(c, 200, 10, 360, 44, 10); c.fill(); txt(c, "BARRES DE CONTRÔLE", 380, 40, "#c7d3f0", 22, "center"); }
        var d = ease(seg(t, 29.5, 30.5)); if (d > 0 && t < 32.0) { A(c, d); txt(c, "ON DESCEND : ÇA FREINE", 380, 600, "#38d27a", 26, "center"); R1(c); }
        var u = ease(seg(t, 32.4, 33.4)); if (u > 0) { A(c, u); txt(c, "ON REMONTE : ÇA RELANCE", 380, 600, "#ff8a2a", 26, "center"); R1(c); }
        var cc = ease(seg(t, 22.8, 23.8)); if (cc > 0 && rods <= 0) { A(c, cc); txt(c, "RÉACTION EN CHAÎNE", 380, 580, "#ffc41a", 28, "center"); R1(c); }
        upd(p);
      }
      function drawHeat(p, t, o) {
        var c = p.c; base(c);
        c.fillStyle = "#ff8a2a"; rr(c, 40, 250, 130, 160, 14); c.fill(); txt(c, "CŒUR", 105, 340, "#0b1426", 28, "center");
        var a = ease(seg(t, 36.0, 37.2)); if (a > 0) { A(c, a); c.strokeStyle = "#ff5a5a"; c.lineWidth = 12; c.beginPath(); c.moveTo(170, 290); c.lineTo(330, 290); c.moveTo(170, 370); c.lineTo(330, 370); c.stroke(); txt(c, "EAU SOUS PRESSION", 250, 230, "#ff5a5a", 22, "center"); txt(c, "RESTE LIQUIDE", 250, 262, "#ff5a5a", 20, "center"); R1(c); }
        var e = ease(seg(t, 40.0, 41.2)); if (e > 0) { A(c, e); c.fillStyle = "#3d5a99"; rr(c, 330, 265, 110, 140, 10); c.fill(); txt(c, "ÉCHANGEUR", 385, 435, "#c7d3f0", 20, "center"); R1(c); }
        var s = ease(seg(t, 42.5, 43.8)); if (s > 0) { A(c, s); c.strokeStyle = "#4aa8ff"; c.lineWidth = 12; c.beginPath(); c.moveTo(440, 330); c.lineTo(580, 330); c.lineTo(580, 470); c.lineTo(730, 470); c.stroke(); txt(c, "SECOND CIRCUIT", 570, 540, "#4aa8ff", 22, "center"); txt(c, "SÉPARÉ DU PREMIER", 570, 572, "#4aa8ff", 20, "center"); R1(c); }
        var h = ease(seg(t, 44.0, 45.4)); if (h > 0) { A(c, h); arrow(c, 385, 255, 385, 185, "#ff8a2a", 8); txt(c, "LA CHALEUR PASSE", 385, 160, "#ff8a2a", 20, "center"); R1(c); }
        upd(p);
      }
      function drawElec(p, t, o) {
        var c = p.c; base(c);
        c.fillStyle = "#3d5a99"; rr(c, 30, 280, 110, 70, 10); c.fill(); txt(c, "ÉCHANGEUR", 85, 268, "#c7d3f0", 18, "center");
        var v = ease(seg(t, 48.7, 50.0)); if (v > 0) { A(c, v); for (var i = 0; i < 6; i++) { var q = ((t * 0.5 + i / 6) % 1); dot(c, 150 + 190 * q, 300 - 4 * i % 20, 9, "rgba(255,255,255,0.85)"); } txt(c, "VAPEUR", 245, 255, "#c7d3f0", 22, "center"); R1(c); }
        var tu = ease(seg(t, 51.4, 52.6)); if (tu > 0) { A(c, tu); turbine(c, 400, 320, 55, t * 5); txt(c, "TURBINE", 400, 410, "#c7d3f0", 22, "center"); R1(c); }
        var al = ease(seg(t, 53.4, 54.6)); if (al > 0) { A(c, al); c.fillStyle = "#2c4a85"; rr(c, 500, 280, 110, 80, 10); c.fill(); txt(c, "ALTERNATEUR", 555, 395, "#c7d3f0", 20, "center"); c.strokeStyle = "#c7d3f0"; c.lineWidth = 5; c.beginPath(); c.moveTo(455, 320); c.lineTo(500, 320); c.stroke(); c.fillStyle = "#ffc41a"; c.beginPath(); c.moveTo(560, 295); c.lineTo(540, 325); c.lineTo(556, 325); c.lineTo(546, 348); c.lineTo(574, 315); c.lineTo(558, 315); c.closePath(); c.fill(); R1(c); }
        var cu = ease(seg(t, 54.8, 56.0)); if (cu > 0) { A(c, cu); arrow(c, 620, 320, 700, 320, "#ffc41a", 8); txt(c, "COURANT", 660, 290, "#ffc41a", 22, "center"); R1(c); }
        var co = ease(seg(t, 56.8, 58.2)); if (co > 0) { A(c, co); c.strokeStyle = "#4aa8ff"; c.lineWidth = 10; c.beginPath(); c.moveTo(400, 460); c.lineTo(85, 460); c.lineTo(85, 360); c.stroke(); txt(c, "REFROIDIE : DE L'EAU, LE CYCLE RECOMMENCE", 380, 520, "#4aa8ff", 22, "center"); R1(c); }
        upd(p);
      }
"""
chips=[NAME("name",0.4,9.9,"UNE CENTRALE NUCLÉAIRE",'#4aa8ff'),S("c1",1.0,5.4,"TOUT REVIENT À CHAUFFER DE L'EAU",Y),S("c2",6.2,9.9,"UNE RÉACTION INVISIBLE ALIMENTE UNE VILLE",R)]
stage('stageA','na',0,10.08,"NUCLÉAIRE",chips,pan(r"""
        drawHook(pf, t, {});"""),LIB2)
chips=[NAME("name",10.4,20.3,"D'ABORD, LA FISSION",'#ffc41a'),S("c1",11.6,16.4,"UN NEUTRON CASSE UN NOYAU D'URANIUM",Y),S("c2",16.6,20.3,"BEAUCOUP DE CHALEUR + DES NEUTRONS",R)]
stage('stageB','nb',10.08,20.5,"LA FISSION",chips,pan(r"""
        drawFission(pf, t, {});"""),LIB2)
chips=[NAME("name",20.9,33.8,"ENSUITE, LA RÉACTION EN CHAÎNE",'#38d27a'),S("c1",22.7,26.3,"LES NEUTRONS CASSENT D'AUTRES NOYAUX",Y),S("c2",26.4,29.3,"DES BARRES ABSORBENT LES NEUTRONS",BL),S("c3",29.4,33.8,"ON DESCEND, ON REMONTE",G)]
stage('stageC','nc',20.5,34.02,"LA CHAÎNE",chips,pan(r"""
        drawChain(pf, t, {});"""),LIB2)
chips=[NAME("name",34.4,46.3,"PUIS, LA CHALEUR",'#4aa8ff'),S("c1",35.9,42.3,"EAU SOUS PRESSION, TOUJOURS LIQUIDE",R),S("c2",42.4,46.3,"UN SECOND CIRCUIT, SÉPARÉ",BL)]
stage('stageD','nd',34.02,46.54,"LA CHALEUR",chips,pan(r"""
        drawHeat(pf, t, {});"""),LIB2)
chips=[NAME("name",46.9,61.0,"ENFIN, L'ÉLECTRICITÉ",'#ff5a5a'),S("c1",48.5,51.2,"L'EAU DEVIENT VAPEUR",Y),S("c2",51.3,56.5,"TURBINE + ALTERNATEUR = COURANT",G),S("c3",56.6,61.0,"REFROIDIE, ELLE REPART",BL)]
stage('stageE','ne',46.54,61.22,"L'ÉLECTRICITÉ",chips,pan(r"""
        drawElec(pf, t, {});"""),LIB2)
chips=[S("s1",62.6,68.05,"DES NOYAUX CASSÉS",BL,290),S("s2",64.0,68.05,"UNE RÉACTION FREINÉE PAR DES BARRES",Y,370),S("s3",65.4,68.05,"DE LA VAPEUR QUI FAIT TOURNER UNE TURBINE",G,450)]
body=LIGHT+BASE+LIB2+r"""
      var pf = mkCP(5.2, 4.24, PW, PH); pf.m.position.set(0, 0.25, 0); scene.add(pf.m);
      function renderAt(t) {
        if (t < T0 - 0.05 || t > T1 + 0.05) return;
        cam(t, 0, 0, 15.5, 0);
        drawHook(pf, 0, {});
        renderer.render(scene, camera);
      }
"""
final_stage(v,'stageF','nf',61.22,74.63,("LE RÉSUMÉ",68.05),("ET TOI ?",68.24),chips,66.0,68.05,(68.24,"Tu aurais cru qu'une<br>centrale fonctionnait<br>comme une grosse<br>bouilloire ?"),68.95,69.15,71.99,72.79,body)
st=[('stageA',0,10.08),('stageB',10.08,20.5),('stageC',20.5,34.02),('stageD',34.02,46.54),('stageE',46.54,61.22),('stageF',61.22,74.63)]
make_index('nucleaire',st,74.63,[],[3.0,6.4,11.6,14.0,16.7,22.8,26.5,29.6,36.0,40.0,42.5,48.7,51.4,53.4,56.8,62.6,68.5])
print('ok')
