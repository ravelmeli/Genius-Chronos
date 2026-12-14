import sys
sys.path.insert(0,'/tmp/claude-0/gen')
from libpan import *
from lib3 import L3
v=V('fusee',('assets/beads.js','assets/abs.js','assets/cab.js','assets/wd.js'))
stage=mkstage(v)
LIB2=JSC+L3+r"""
      function rocket(c, x, y, s, fl, up) {
        c.fillStyle = "#c7d3f0"; rr(c, x - 16 * s, y - 70 * s, 32 * s, 110 * s, 14 * s); c.fill();
        c.fillStyle = "#ff5a5a"; c.beginPath(); c.moveTo(x - 16 * s, y - 56 * s); c.quadraticCurveTo(x, y - 110 * s, x + 16 * s, y - 56 * s); c.fill();
        c.fillStyle = "#4aa8ff"; c.beginPath(); c.arc(x, y - 36 * s, 7 * s, 0, 6.3); c.fill();
        c.fillStyle = "#ff5a5a"; c.beginPath(); c.moveTo(x - 16 * s, y + 20 * s); c.lineTo(x - 34 * s, y + 46 * s); c.lineTo(x - 16 * s, y + 40 * s); c.fill(); c.beginPath(); c.moveTo(x + 16 * s, y + 20 * s); c.lineTo(x + 34 * s, y + 46 * s); c.lineTo(x + 16 * s, y + 40 * s); c.fill();
        if (fl > 0) { var L = (36 + 14 * Math.sin(Math.max(0, fl) * 30)) * s * fl; c.fillStyle = "#ffc41a"; c.beginPath(); c.moveTo(x - 11 * s, y + 40 * s); c.lineTo(x, y + 40 * s + L); c.lineTo(x + 11 * s, y + 40 * s); c.fill(); c.fillStyle = "#ff8a2a"; c.beginPath(); c.moveTo(x - 6 * s, y + 40 * s); c.lineTo(x, y + 40 * s + L * 0.6); c.lineTo(x + 6 * s, y + 40 * s); c.fill(); }
      }
      function stars(c, a) { c.fillStyle = "rgba(255,255,255," + a + ")"; for (var i = 0; i < 40; i++) { var x = 30 + (i * 97) % 700, y = 30 + (i * 53) % 560; c.fillRect(x, y, 3, 3); } }
      function drawHook(p, t, o) {
        var c = p.c; base(c); c.fillStyle = "#1d2a4d"; c.fillRect(250, 560, 260, 24);
        rocket(c, 380, 430, 1.6, 0, 0);
        var a = ease(seg(t, 1.0, 2.0)); A(c, a); arrow(c, 600, 300, 600, 460, "#ff5a5a", 8); txt(c, "POIDS", 600, 280, "#ff5a5a", 24, "center"); R1(c);
        var m = ease(seg(t, 4.7, 5.6)); if (m > 0) { A(c, m); txt(c, "?", 160, 330, "#ffc41a", 100, "center"); R1(c); }
        upd(p);
      }
      function drawPush(p, t, o) {
        var c = p.c; base(c); var v = ease(seg(t, 18.4, 19.4)); stars(c, 0.9 * v);
        var f = ease(seg(t, 9.0, 10.0)); rocket(c, 380, 250, 1.6, f, 0);
        var g = ease(seg(t, 10.5, 12.0)); if (g > 0) { A(c, g); arrow(c, 380, 400, 380, 530, "#ffc41a", 10); txt(c, "GAZ ÉJECTÉS", 540, 470, "#ffc41a", 24, "center"); R1(c); }
        var r = ease(seg(t, 12.8, 14.2)); if (r > 0) { A(c, r); arrow(c, 250, 330, 250, 190, "#38d27a", 10); txt(c, "POUSSÉE", 140, 260, "#38d27a", 24, "center"); R1(c); }
        var a = ease(seg(t, 14.9, 15.9)); if (a > 0) { A(c, a); txt(c, "ACTION = RÉACTION", 380, 60, "#c7d3f0", 26, "center"); R1(c); }
        var vd = ease(seg(t, 16.5, 17.5)); if (vd > 0) { A(c, vd); txt(c, "MARCHE DANS LE VIDE", 380, 600, "#38d27a", 24, "center"); R1(c); }
        upd(p);
      }
      function drawLift(p, t, o) {
        var c = p.c; base(c);
        var w = 1 - 0.5 * ease(seg(t, 24.6, 28.0));
        var lift = ease(seg(t, 26.0, 29.3)) * 190;
        c.fillStyle = "#1d2a4d"; c.fillRect(100, 580, 560, 20);
        rocket(c, 380, 440 - lift, 1.4, ease(seg(t, 22.5, 23.5)), 0);
        var a = ease(seg(t, 21.9, 22.9)); if (a > 0) { A(c, a); arrow(c, 190, 500 - lift, 190, 500 - lift - 150, "#38d27a", 10); txt(c, "POUSSÉE", 190, 330 - lift, "#38d27a", 22, "center"); R1(c); }
        var b = ease(seg(t, 23.2, 24.2)); if (b > 0) { A(c, b); arrow(c, 570, 340 - lift, 570, 340 - lift + 150 * w, "#ff5a5a", 10); txt(c, "POIDS", 570, 320 - lift, "#ff5a5a", 22, "center"); R1(c); }
        var f = ease(seg(t, 24.6, 25.6)); if (f > 0) { A(c, f); c.fillStyle = "#101c38"; rr(c, 40, 40, 200, 40, 10); c.fill(); c.fillStyle = "#ffc41a"; c.fillRect(46, 46, 188 * w, 28); txt(c, "CARBURANT", 140, 100, "#c7d3f0", 18, "center"); R1(c); }
        upd(p);
      }
      function drawStages(p, t, o) {
        var c = p.c; base(c); stars(c, 0.5);
        var sep = ease(seg(t, 34.5, 36.5));
        var a = ease(seg(t, 31.0, 32.0));
        c.fillStyle = "#8aa0d8"; var yb = 360 + 120 * sep, xb = 380 - 40 * sep;
        c.save(); c.globalAlpha = 1 - 0.85 * ease(seg(t, 36.0, 38.0)); c.translate(xb, yb); c.rotate(0.5 * sep); c.fillStyle = "#8aa0d8"; rr(c, -26, -20, 52, 130, 8); c.fill(); c.restore();
        var up = ease(seg(t, 35.5, 38.5)) * 90;
        rocket(c, 380, 290 - up, 1.1, 1, 0);
        var e = ease(seg(t, 32.0, 33.0)); if (e > 0) { A(c, e * (1 - sep)); txt(c, "RÉSERVOIR VIDE", 570, 420, "#ff5a5a", 22, "center"); R1(c); }
        var l = ease(seg(t, 34.6, 35.6)); if (l > 0) { A(c, l); txt(c, "LARGUÉ", 570, 520, "#ff5a5a", 24, "center"); R1(c); }
        var m = ease(seg(t, 37.4, 38.4)); if (m > 0) { A(c, m); txt(c, "PLUS LÉGÈRE, ELLE ACCÉLÈRE", 380, 50, "#38d27a", 22, "center"); R1(c); }
        upd(p);
      }
      function drawOrbit(p, t, o) {
        var c = p.c; base(c); stars(c, 0.6);
        c.fillStyle = "#16406e"; c.beginPath(); c.arc(380, 880, 520, 0, 6.3); c.fill();
        c.strokeStyle = "#ffc41a"; c.lineWidth = 3; c.setLineDash([8, 8]); var k = ease(seg(t, 43.0, 48.5));
        c.beginPath(); for (var i = 0; i <= 60; i++) { var q = i / 60 * k; var x = 90 + 520 * q, y = 330 - 150 * Math.sin(q * 1.6) * (q < 1 ? 1 : 1) + 90 * q * q; if (i == 0) c.moveTo(x, y); else c.lineTo(x, y); } c.stroke(); c.setLineDash([]);
        var ap = ease(seg(t, 41.8, 42.8)); if (ap > 0) { A(c, ap); arrow(c, 120, 150, 120, 60, "#38d27a", 8); txt(c, "MONTER NE SUFFIT PAS", 330, 100, "#c7d3f0", 22, "center"); R1(c); }
        var s = ease(seg(t, 43.2, 44.4)); if (s > 0) { A(c, s); arrow(c, 120, 200, 300, 200, "#ffc41a", 10); txt(c, "VITESSE LATÉRALE", 215, 245, "#ffc41a", 22, "center"); R1(c); }
        var n = ease(seg(t, 46.0, 47.0)); if (n > 0) { A(c, n); txt(c, "≈ 8 KM/S", 560, 150, "#ffc41a", 34, "center"); R1(c); }
        var o2 = ease(seg(t, 50.3, 51.3)); if (o2 > 0) { A(c, o2); txt(c, "IL TOMBE EN PERMANENCE", 380, 440, "#c7d3f0", 22, "center"); R1(c); }
        var cc = ease(seg(t, 52.9, 53.9)); if (cc > 0) { A(c, cc); txt(c, "MAIS LA TERRE SE COURBE", 380, 480, "#38d27a", 22, "center"); R1(c); }
        var sx = 380 + 250 * Math.cos(t * 0.8 - 1.2), sy = 880 - 640 * Math.abs(Math.sin(0)) ; 
        var sa = ease(seg(t, 50.0, 51.0)); if (sa > 0) { A(c, sa); dot(c, 380 + 300 * Math.cos(-1.57 + (t - 50) * 0.4), 880 + 600 * Math.sin(-1.57 + (t - 50) * 0.4) * 0.97 - 40, 12, "#ffc41a"); R1(c); }
        upd(p);
      }
"""
chips=[NAME("name",0.4,7.3,"UNE FUSÉE PÈSE DES TONNES",'#4aa8ff'),S("c1",1.0,4.4,"ET POURTANT, ELLE DÉCOLLE",Y),S("c2",4.6,7.3,"COMMENT S'ARRACHER À LA GRAVITÉ ?",R)]
stage('stageA','fa',0,7.5,"FUSÉE",chips,pan(r"""
        drawHook(pf, t, {});"""),LIB2)
chips=[NAME("name",7.9,19.8,"D'ABORD, LA POUSSÉE",'#ffc41a'),S("c1",9.2,14.6,"DES GAZ ÉJECTÉS VERS LE BAS",Y),S("c2",14.9,19.8,"ACTION ET RÉACTION, MÊME DANS LE VIDE",G)]
stage('stageB','fb',7.5,20.0,"LA POUSSÉE",chips,pan(r"""
        drawPush(pf, t, {});"""),LIB2)
chips=[NAME("name",20.4,29.7,"ENSUITE, LE DÉCOLLAGE",'#38d27a'),S("c1",21.9,24.5,"LA POUSSÉE DOIT DÉPASSER LE POIDS",Y),S("c2",24.6,29.7,"AU DÉBUT, ELLE PORTE SURTOUT DU CARBURANT",R)]
stage('stageC','fc',20.0,29.92,"LE DÉCOLLAGE",chips,pan(r"""
        drawLift(pf, t, {});"""),LIB2)
chips=[NAME("name",30.3,39.8,"PUIS, LES ÉTAGES",'#4aa8ff'),S("c1",31.9,34.3,"UN RÉSERVOIR VIDE = POIDS INUTILE",R),S("c2",34.5,39.8,"ON LE LARGUE, ELLE ACCÉLÈRE",G)]
stage('stageD','fd',29.92,39.98,"LES ÉTAGES",chips,pan(r"""
        drawStages(pf, t, {});"""),LIB2)
chips=[NAME("name",40.3,56.1,"ENFIN, LA VITESSE",'#ff5a5a'),S("c1",41.7,45.8,"IL FAUT ALLER TRÈS VITE SUR LE CÔTÉ",Y),S("c2",46.1,50.2,"ENVIRON 8 KM PAR SECONDE",BL),S("c3",50.3,56.1,"IL TOMBE, MAIS LA TERRE SE COURBE",G)]
stage('stageE','fe',39.98,56.3,"LA VITESSE",chips,pan(r"""
        drawOrbit(pf, t, {});"""),LIB2)
chips=[S("s1",57.4,62.5,"UNE POUSSÉE PAR RÉACTION",BL,290),S("s2",58.8,62.5,"DES ÉTAGES QU'ON LARGUE",Y,370),S("s3",60.1,62.5,"BEAUCOUP DE VITESSE SUR LE CÔTÉ",G,450)]
body=LIGHT+BASE+LIB2+r"""
      var pf = mkCP(5.2, 4.24, PW, PH); pf.m.position.set(0, 0.25, 0); scene.add(pf.m);
      function renderAt(t) {
        if (t < T0 - 0.05 || t > T1 + 0.05) return;
        cam(t, 0, 0, 15.5, 0);
        drawHook(pf, 0, {});
        renderer.render(scene, camera);
      }
"""
final_stage(v,'stageF','ff',56.3,67.48,("LE RÉSUMÉ",62.53),("ET TOI ?",62.68),chips,60.4,62.53,(62.68,"Tu as déjà regardé un<br>lancement de fusée en direct ?"),63.4,63.6,65.25,65.87,body)
st=[('stageA',0,7.5),('stageB',7.5,20.0),('stageC',20.0,29.92),('stageD',29.92,39.98),('stageE',39.98,56.3),('stageF',56.3,67.48)]
make_index('fusee',st,67.48,[],[1.0,4.7,9.0,10.5,12.8,22.5,24.6,26.0,34.5,43.2,46.0,50.3,57.4,62.9])
print('ok')
