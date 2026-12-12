import sys
sys.path.insert(0,'/tmp/claude-0/gen')
from libpan import *
from lib3 import L3
v=V('gps',('assets/beads.js','assets/abs.js','assets/cab.js','assets/wd.js'))
stage=mkstage(v)
LIB2=JSC+L3+r"""
      function earth(c, cx, cy, r) { c.fillStyle = "#1f5fa8"; c.beginPath(); c.arc(cx, cy, r, 0, 6.3); c.fill(); c.fillStyle = "#2f9a62"; c.beginPath(); c.arc(cx - r * 0.3, cy - r * 0.2, r * 0.35, 0, 6.3); c.fill(); c.beginPath(); c.arc(cx + r * 0.35, cy + r * 0.3, r * 0.25, 0, 6.3); c.fill(); }
      function sat(c, x, y, col) { c.fillStyle = col || "#c7d3f0"; c.fillRect(x - 9, y - 9, 18, 18); c.fillStyle = "#4aa8ff"; c.fillRect(x - 30, y - 6, 18, 12); c.fillRect(x + 12, y - 6, 18, 12); }
      function phone(c, x, y) { c.fillStyle = "#1d2230"; rr(c, x - 22, y - 38, 44, 76, 8); c.fill(); c.fillStyle = "#2c4a85"; rr(c, x - 17, y - 30, 34, 58, 4); c.fill(); }
      function drawOrbit(p, t, o) {
        var c = p.c; base(c); earth(c, 380, 330, 110);
        var n = 8, k = ease(seg(t, o.t0, o.t0 + 1.5));
        for (var i = 0; i < n; i++) { var a = t * 0.35 + i * 6.283 / n, r = 230; var X = 380 + r * Math.cos(a), Y = 330 + r * 0.85 * Math.sin(a); if (i / n < k) sat(c, X, Y); }
        return c;
      }
      function drawHook(p, t, o) {
        var c = drawOrbit(p, t, { t0: 0.5 });
        var m = ease(seg(t, 3.7, 4.5)); if (m > 0) { A(c, m); phone(c, 380, 330); txt(c, "?", 440, 300, "#ffc41a", 60, "center"); R1(c); }
        upd(p);
      }
      function drawSats(p, t, o) {
        var c = drawOrbit(p, t, { t0: 9.0 });
        var a = ease(seg(t, 10.0, 11.0)); if (a > 0) { A(c, a); c.strokeStyle = "#ffc41a"; c.lineWidth = 3; c.beginPath(); c.moveTo(380, 330); c.lineTo(380 + 110 * 0.71, 330 - 110 * 0.71); c.stroke(); txt(c, "≈ 20 000 km", 560, 90, "#ffc41a", 26, "center"); R1(c); }
        var b = ease(seg(t, 15.0, 16.0)); if (b > 0) { A(c, b); c.fillStyle = "#101c38"; rr(c, 30, 30, 300, 90, 14); c.fill(); txt(c, "HORLOGE ATOMIQUE", 180, 65, "#38d27a", 22, "center"); txt(c, "HEURE + POSITION", 180, 100, "#ffc41a", 22, "center"); R1(c); }
        upd(p);
      }
      function drawTravel(p, t, o) {
        var c = p.c; base(c); sat(c, 200, 130, "#c7d3f0"); phone(c, 560, 470);
        var k = ease(seg(t, 22.8, 25.5)); c.strokeStyle = "#38d27a"; c.lineWidth = 3; c.setLineDash([10, 8]); c.beginPath(); c.moveTo(220, 145); c.lineTo(220 + 330 * k, 145 + 300 * k); c.stroke(); c.setLineDash([]);
        dot(c, 220 + 330 * k, 145 + 300 * k, 9, "#ffc41a");
        var a = ease(seg(t, 26.0, 27.0)); if (a > 0) { A(c, a); txt(c, "VITESSE DE LA LUMIÈRE", 190, 330, "#ffc41a", 22, "center"); R1(c); }
        var b = ease(seg(t, 28.0, 29.5)); if (b > 0) { A(c, b); c.fillStyle = "#101c38"; rr(c, 60, 480, 340, 110, 14); c.fill(); txt(c, "VITESSE × TEMPS", 230, 525, "#c7d3f0", 26, "center"); txt(c, "= DISTANCE", 230, 565, "#38d27a", 30, "center"); R1(c); }
        upd(p);
      }
      function drawInter(p, t, o) {
        var c = p.c; base(c);
        var s1 = ease(seg(t, 34.4, 35.4)), s2 = ease(seg(t, 36.0, 37.0)), s3 = ease(seg(t, 38.9, 40.0)), s4 = ease(seg(t, 43.2, 44.2));
        var P = [[250, 330, 160, "#4aa8ff"], [460, 300, 150, "#ffc41a"], [380, 470, 150, "#38d27a"]];
        c.lineWidth = 4;
        [s1, s2, s3].forEach(function (s, i) { if (s > 0) { A(c, s); c.strokeStyle = P[i][3]; c.beginPath(); c.arc(P[i][0], P[i][1], P[i][2] * s, 0, 6.3); c.stroke(); R1(c); } });
        if (s1 > 0 && s2 <= 0) { A(c, s1); txt(c, "UNE SPHÈRE", 380, 90, "#4aa8ff", 26, "center"); R1(c); }
        if (s2 > 0 && s3 <= 0) { A(c, s2); txt(c, "UN CERCLE", 380, 90, "#ffc41a", 26, "center"); R1(c); }
        if (s3 > 0) { A(c, s3); txt(c, "2 POINTS POSSIBLES", 380, 90, "#38d27a", 26, "center"); dot(c, 385, 395, 10, "#ff5a5a"); dot(c, 385, 235, 10, "#ff5a5a"); R1(c); }
        var e = ease(seg(t, 41.0, 42.0)); if (e > 0) { A(c, e); txt(c, "UN SEUL PRÈS", 130, 560, "#c7d3f0", 22, "center"); txt(c, "DE LA TERRE", 130, 592, "#c7d3f0", 22, "center"); R1(c); }
        if (s4 > 0) { A(c, s4); sat(c, 660, 50); txt(c, "4e : CORRIGE", 640, 105, "#ffc41a", 22, "center"); txt(c, "L'HORLOGE", 640, 135, "#ffc41a", 22, "center"); R1(c); }
        upd(p);
      }
      function drawRel(p, t, o) {
        var c = p.c; base(c); earth(c, 190, 510, 80); sat(c, 560, 150);
        function clock(x, y, ph, col) { c.strokeStyle = col; c.lineWidth = 5; c.beginPath(); c.arc(x, y, 50, 0, 6.3); c.stroke(); c.beginPath(); c.moveTo(x, y); c.lineTo(x + 40 * Math.sin(ph), y - 40 * Math.cos(ph)); c.stroke(); }
        var a = ease(seg(t, 50.8, 51.8)); if (a > 0) { A(c, a); clock(190, 300, t * 2.0, "#4aa8ff"); clock(560, 280, t * 2.15, "#ffc41a"); txt(c, "SOL", 190, 370, "#4aa8ff", 20, "center"); txt(c, "SATELLITE", 560, 360, "#ffc41a", 20, "center"); R1(c); }
        var b = ease(seg(t, 54.3, 55.3)); if (b > 0) { A(c, b); txt(c, "CORRECTION", 375, 250, "#38d27a", 28, "center"); R1(c); }
        var d = ease(seg(t, 55.8, 56.8)); if (d > 0) { A(c, d); txt(c, "SANS ÇA : PLUSIEURS KM", 530, 420, "#ff5a5a", 22, "center"); txt(c, "D'ERREUR PAR JOUR", 530, 450, "#ff5a5a", 22, "center"); R1(c); }
        var e = ease(seg(t, 60.1, 61.1)); if (e > 0) { A(c, e); c.fillStyle = "#101c38"; rr(c, 330, 545, 380, 50, 12); c.fill(); phone(c, 360, 570); txt(c, "N'ENVOIE RIEN", 540, 578, "#c7d3f0", 22, "center"); R1(c); }
        var f = ease(seg(t, 62.3, 63.3)); if (f > 0) { A(c, f); txt(c, "IL ÉCOUTE", 540, 510, "#38d27a", 24, "center"); R1(c); }
        upd(p);
      }
"""
chips=[NAME("name",0.4,7.0,"TON TÉLÉPHONE SAIT OÙ TU ES",'#4aa8ff'),S("c1",1.0,3.6,"PAS DE CARTE SOUS LES YEUX",Y),S("c2",3.7,7.0,"COMMENT FAIT-IL ?",R)]
stage('stageA','ga',0,7.26,"GPS",chips,pan(r"""
        drawHook(pf, t, {});"""),LIB2)
chips=[NAME("name",7.6,20.3,"D'ABORD, LES SATELLITES",'#ffc41a'),S("c1",9.1,14.5,"UNE TRENTAINE À ~20 000 KM",Y),S("c2",14.9,20.3,"HORLOGE ATOMIQUE + POSITION",G)]
stage('stageB','gb',7.26,20.52,"LES SATELLITES",chips,pan(r"""
        drawSats(pf, t, {});"""),LIB2)
chips=[NAME("name",20.9,32.3,"ENSUITE, LE TEMPS DE TRAJET",'#38d27a'),S("c1",22.7,26.0,"LE SIGNAL VOYAGE À LA LUMIÈRE",BL),S("c2",26.1,32.3,"VITESSE × TEMPS = DISTANCE",Y)]
stage('stageC','gc',20.52,32.46,"TEMPS DE TRAJET",chips,pan(r"""
        drawTravel(pf, t, {});"""),LIB2)
chips=[NAME("name",32.8,48.2,"PUIS, L'INTERSECTION",'#4aa8ff'),S("c1",34.3,38.8,"1 SATELLITE : UNE SPHÈRE",BL),S("c2",38.9,43.0,"3 SATELLITES : 2 POINTS",Y),S("c3",43.1,48.2,"LE 4e CORRIGE L'HORLOGE",G)]
stage('stageD','gd',32.46,48.46,"INTERSECTION",chips,pan(r"""
        drawInter(pf, t, {});"""),LIB2)
chips=[NAME("name",48.8,63.7,"ENFIN, LA RELATIVITÉ",'#ff5a5a'),S("c1",50.7,55.6,"HORLOGES À DES RYTHMES DIFFÉRENTS",Y),S("c2",55.7,59.9,"SANS CORRECTION : KM D'ERREUR",R),S("c3",60.0,63.7,"TON TÉLÉPHONE N'ENVOIE RIEN",G)]
stage('stageE','ge',48.46,63.88,"LA RELATIVITÉ",chips,pan(r"""
        drawRel(pf, t, {});"""),LIB2)
chips=[S("s1",64.3,69.8,"DES HORLOGES ATOMIQUES",BL,290),S("s2",65.8,69.8,"DES DISTANCES MESURÉES",Y,370),S("s3",67.1,69.8,"UNE CORRECTION RELATIVISTE",G,450)]
body=LIGHT+BASE+LIB2+r"""
      var pf = mkCP(5.2, 4.24, PW, PH); pf.m.position.set(0, 0.25, 0); scene.add(pf.m);
      function renderAt(t) {
        if (t < T0 - 0.05 || t > T1 + 0.05) return;
        cam(t, 0, 0, 15.5, 0);
        drawOrbit(pf, 0, { t0: 0 }); upd(pf);
        renderer.render(scene, camera);
      }
"""
final_stage(v,'stageF','gf',63.88,74.66,("LE RÉSUMÉ",69.8),("ET TOI ?",69.96),chips,67.7,69.8,(69.96,"Tu utilises le GPS<br>tous les jours ?"),70.7,70.9,72.05,73.01,body)
st=[('stageA',0,7.26),('stageB',7.26,20.52),('stageC',20.52,32.46),('stageD',32.46,48.46),('stageE',48.46,63.88),('stageF',63.88,74.66)]
make_index('gps',st,74.66,[],[0.5,3.7,10.0,15.0,22.8,28.0,34.4,36.0,38.9,43.2,50.8,54.3,60.1,64.3,70.2])
print('ok')
