import sys
sys.path.insert(0,'/tmp/claude-0/gen')
from libpan import *
from lib3 import L3
v=V('grippe',('assets/beads.js','assets/abs.js','assets/cab.js','assets/wd.js'))
stage=mkstage(v)
LIB2=JSC+L3+r"""
      function drawHook(p, t, o) {
        var c = p.c; base(c);
        for (var i = 0; i < 15; i++) { var x = 110 + (i % 5) * 135, y = 170 + Math.floor(i / 5) * 140; var sick = t > 1.0 + i * 0.28 + (i % 2) * 0.2; person(c, x, y, 0.9, sick ? "#ff6a5a" : "#9fb8e8"); if (sick && t < 1.0 + i * 0.28 + 0.8 + (i % 2) * 0.2) { c.strokeStyle = "#ffc41a"; c.lineWidth = 4; c.beginPath(); c.arc(x, y - 34, 26, 0, 6.3); c.stroke(); } }
        var q = ease(seg(t, 6.0, 6.5)); if (q > 0) { A(c, q); txt(c, "?", 380, 585, "#ffc41a", 70, "center"); R1(c); }
        upd(p);
      }
      function drawTrans(p, t, o) {
        var c = p.c; base(c); person(c, 120, 230, 1.5, "#ff6a5a"); person(c, 640, 230, 1.5, "#9fb8e8");
        var g = seg(t, 10.8, 16.4); if (g > 0) { for (var i = 0; i < 14; i++) { var ph = (g * 3 + i * 0.13) % 1, x = 190 + ph * 380, y = 200 + 40 * Math.sin(i * 1.7 + ph * 5); A(c, 1 - 0.4 * ph); dot(c, x, y, 7, "#ffc41a"); R1(c); } }
        var s = ease(seg(t, 16.9, 17.6)); if (s > 0) { A(c, s); c.fillStyle = "#3d5a99"; rr(c, 100, 470, 300, 24, 8); c.fill(); for (var i = 0; i < 6; i++) dot(c, 130 + i * 48, 462, 8, "#ffc41a"); arrow(c, 400, 460, 590, 300, "#ffc41a", 8); txt(c, "SURFACE", 250, 530, "#c7d3f0", 24, "center"); R1(c); }
        var f = ease(seg(t, 18.4, 19.2)); if (f > 0) { A(c, f); dot(c, 640, 330, 16, "#ffc41a"); txt(c, "VISAGE", 640, 420, "#c7d3f0", 24, "center"); R1(c); }
        var ct = ease(seg(t, 21.0, 21.8)); if (ct > 0) { A(c, ct); for (var i = 0; i < 5; i++) dot(c, 620 + (i % 3) * 14, 240 + Math.floor(i / 3) * 16, 6, "#ffc41a"); txt(c, "PAS ENCORE DE SYMPTÔMES", 380, 600, "#ffc41a", 24, "center"); R1(c); }
        upd(p);
      }
      function drawWinter(p, t, o) {
        var c = p.c; base(c); var near = ease(seg(t, 30.9, 32.4));
        var a = ease(seg(t, 24.8, 25.6)); A(c, a); for (var i = 0; i < 6; i++) flake(c, 60 + i * 130, 50 + (i % 2) * 24, 15); R1(c);
        var r = ease(seg(t, 26.0, 26.8)); if (r > 0) { A(c, r); c.strokeStyle = "#8fb8ff"; c.lineWidth = 8; c.strokeRect(100, 120, 560, 250); for (var i = 0; i < 5; i++) person(c, 190 + i * (110 - 34 * near) + 34 * near * 1.2 + 0, 270, 0.9, "#9fb8e8"); txt(c, "AIR PEU RENOUVELÉ", 380, 420, "#c7d3f0", 26, "center"); R1(c); }
        var b = ease(seg(t, 33.4, 34.2)); if (b > 0) { A(c, b); txt(c, "SURVIE DU VIRUS", 40, 462, "#c7d3f0", 22); c.fillStyle = "#8fb8ff"; rr(c, 40, 478, 360 * ease(seg(t, 33.8, 35.4)), 26, 10); c.fill(); txt(c, "AIR FROID ET SEC", 420, 498, "#8fb8ff", 20); c.fillStyle = "#6b7a9c"; rr(c, 40, 518, 160 * ease(seg(t, 34.0, 35.4)), 26, 10); c.fill(); txt(c, "AUTRE AIR", 220, 538, "#6b7a9c", 20); R1(c); }
        upd(p);
      }
      function drawGrow(p, t, o) {
        var c = p.c; base(c); var f = (1 - 0.7 * ease(seg(t, 42.8, 43.4))) * (1 - ease(seg(t, 45.0, 45.4)));
        var lv = [[380], [260, 500], [170, 330, 430, 590], [125, 215, 285, 375, 385, 475, 545, 635]], ts = [38.0, 39.0, 40.2, 41.4];
        A(c, f);
        for (var l = 0; l < 4; l++) { var a = ease(seg(t, ts[l], ts[l] + 0.5)); if (a <= 0) continue; for (var k = 0; k < lv[l].length; k++) { var X = lv[l][k], Y = 70 + l * 85; if (l > 0) { var par = lv[l - 1][Math.floor(k / 2)]; c.strokeStyle = "#ff6a5a"; c.lineWidth = 3; c.beginPath(); c.moveTo(par, Y - 85 + 14); c.lineTo(X, Y - 14); c.stroke(); } dot(c, X, Y, 14, "#ff6a5a"); } }
        R1(c);
        var g = seg(t, 42.8, 44.8); if (g > 0 && t < 45.4) { A(c, 1 - ease(seg(t, 45.0, 45.4))); c.strokeStyle = "#3d5a99"; c.lineWidth = 4; c.beginPath(); c.moveTo(80, 330); c.lineTo(80, 580); c.lineTo(700, 580); c.stroke(); c.strokeStyle = "#ffc41a"; c.lineWidth = 8; c.beginPath(); for (var i = 0; i <= 40; i++) { var q = i / 40; if (q > g) break; var x = 80 + q * 620, y = 580 - 240 * (Math.exp(3.2 * q) - 1) / (Math.exp(3.2) - 1); if (i == 0) c.moveTo(x, y); else c.lineTo(x, y); } c.stroke(); txt(c, "NOMBRE DE CAS", 90, 330, "#c7d3f0", 20); R1(c); }
        var d = ease(seg(t, 45.2, 46.0)); if (d > 0) { A(c, d); c.fillStyle = "#1d2a4d"; rr(c, 60, 300, 640, 40, 20); c.fill(); person(c, 90, 320, 0.45, "#ff6a5a"); txt(c, "INFECTION", 60, 280, "#c7d3f0", 22); txt(c, "SYMPTÔMES", 700, 280, "#c7d3f0", 22, "right"); c.fillStyle = "#ffc41a"; rr(c, 150, 306, 480 * ease(seg(t, 46.2, 48.6)), 28, 14); c.fill(); txt(c, "1 À 4 JOURS", 380, 400, "#ffc41a", 40, "center"); R1(c); }
        var h = ease(seg(t, 49.2, 50.0)); if (h > 0) { A(c, h); for (var i = 0; i < 6; i++) dot(c, 150 + ((t * 40 + i * 90) % 480), 320, 6, "#ff6a5a"); txt(c, "LE VIRUS AVANCE EN SILENCE", 380, 500, "#ff6a5a", 28, "center"); R1(c); }
        upd(p);
      }
      function drawMut(p, t, o) {
        var c = p.c; base(c); var ch = ease(seg(t, 54.6, 56.8)), sh = (t > 57.4 && t < 59.8) ? 12 * Math.sin(t * 30) : 0, ad = ease(seg(t, 60.2, 61.2));
        virus(c, 380, 220, 52, ch < 0.5 ? "#ff6a5a" : "#b26bff", ch > 0.5);
        var a = ease(seg(t, 54.4, 55.0)) ; A(c, a); c.strokeStyle = "#38d27a"; c.lineWidth = 10; var ax = 380 + sh, ay = 420; c.beginPath(); c.moveTo(ax, ay + 80); c.lineTo(ax, ay); c.moveTo(ax, ay); c.lineTo(ax - 40, ay - 40); c.moveTo(ax, ay); c.lineTo(ax + 40, ay - 40); c.stroke(); R1(c);
        var x = ease(seg(t, 57.4, 58.0)); if (x > 0 && ad < 0.5) { A(c, x); cross(c, 380, 330, 30); txt(c, "RECONNU MOINS BIEN", 380, 590, "#ff5a5a", 28, "center"); R1(c); }
        if (ad > 0) { A(c, ad); check(c, 380, 330, 30); txt(c, "VACCIN ADAPTÉ", 380, 590, "#38d27a", 32, "center"); R1(c); }
        upd(p);
      }
      function drawTips(p, t, o) { var c = p.c; base(c); checklist(c, t, [["LAVE-TOI LES MAINS", 65.0, 1], ["AÈRE LES PIÈCES", 66.3, 1], ["RESTE CHEZ TOI SI TU ES MALADE", 67.6, 1]], 120, 140); upd(p); }
"""
chips=[NAME("name",0.4,8.6,"POURQUOI LA GRIPPE SE PROPAGE",'#4aa8ff'),S("c1",1.0,5.5,"TOUT LE MONDE MALADE EN MÊME TEMPS",R),S("c2",5.8,8.6,"COMMENT ÇA DÉMARRE SI VITE ?",Y)]
stage('stageA','ga',0,8.7,"GRIPPE",chips,pan(r"""
        drawHook(pf, t, {});"""),LIB2)
chips=[NAME("name",9.0,24.3,"D'ABORD, LA TRANSMISSION",'#ffc41a'),S("c1",10.2,16.5,"DES GOUTTELETTES AVEC LE VIRUS",Y),S("c2",16.9,20.7,"UNE SURFACE, PUIS TON VISAGE",BL),S("c3",20.9,24.3,"CONTAGIEUX AVANT LES SYMPTÔMES",R)]
stage('stageB','gb',8.7,24.4,"LA TRANSMISSION",chips,pan(r"""
        drawTrans(pf, t, {});"""),LIB2)
chips=[NAME("name",24.8,36.2,"ENSUITE, L'HIVER",'#8fb8ff'),S("c1",26.0,30.8,"ON RESTE DANS DES PIÈCES FERMÉES",BL),S("c2",30.9,33.2,"LES GENS SONT PLUS PROCHES",Y),S("c3",33.3,36.2,"LE VIRUS SURVIT MIEUX AU FROID SEC",G)]
stage('stageC','gc',24.4,36.3,"L'HIVER",chips,pan(r"""
        drawWinter(pf, t, {});"""),LIB2)
chips=[NAME("name",36.7,52.6,"PUIS, LA CROISSANCE",'#38d27a'),S("c1",38.0,42.6,"CHAQUE MALADE EN CONTAMINE PLUS D'UN",Y),S("c2",42.8,44.9,"CROISSANCE EXPONENTIELLE",R),S("c3",45.0,48.9,"1 À 4 JOURS AVANT LES SYMPTÔMES",BL),S("c4",49.0,52.6,"LE VIRUS AVANCE SANS SE VOIR",G)]
stage('stageD','gd',36.3,52.7,"LA CROISSANCE",chips,pan(r"""
        drawGrow(pf, t, {});"""),LIB2)
chips=[NAME("name",53.1,62.8,"ENFIN, LES MUTATIONS",'#ff7ac8'),S("c1",54.4,56.9,"LE VIRUS CHANGE CHAQUE ANNÉE",Y),S("c2",57.0,59.9,"L'IMMUNITÉ LE RECONNAÎT MOINS BIEN",R),S("c3",60.0,62.8,"LE VACCIN EST ADAPTÉ CHAQUE ANNÉE",G)]
stage('stageE','ge',52.7,62.9,"LES MUTATIONS",chips,pan(r"""
        drawMut(pf, t, {});"""),LIB2)
chips=[NAME("name",63.2,69.4,"COMMENT LIMITER LA PROPAGATION",'#38d27a'),S("c1",64.9,66.2,"LAVE-TOI LES MAINS",G),S("c2",66.3,67.5,"AÈRE LES PIÈCES",BL),S("c3",67.6,69.4,"RESTE CHEZ TOI SI TU ES MALADE",Y)]
stage('stageF','gf',62.9,69.5,"LES GESTES",chips,pan(r"""
        drawTips(pf, t, {});"""),LIB2)
chips=[S("s1",70.0,76.7,"UNE TRANSMISSION DISCRÈTE",BL,290),S("s2",71.4,76.7,"UN HIVER QUI RAPPROCHE",Y,370),S("s3",72.9,76.7,"UNE CROISSANCE, UN VIRUS QUI CHANGE",G,450)]
body=LIGHT+BASE+LIB2+r"""
      var pf = mkCP(5.2, 4.24, PW, PH); pf.m.position.set(0, 0.25, 0); scene.add(pf.m);
      function renderAt(t) {
        if (t < T0 - 0.05 || t > T1 + 0.05) return;
        cam(t, 0, 0, 15.5, 0);
        drawHook(pf, 0, {});
        renderer.render(scene, camera);
      }
"""
final_stage(v,'stageG','gg',69.5,81.87,("LE RÉSUMÉ",76.7),("ET TOI ?",76.86),chips,74.4,76.7,(76.86,"Tu as déjà attrapé<br>la grippe cet hiver ?"),77.6,77.8,79.33,80.21,body)
st=[('stageA',0,8.7),('stageB',8.7,24.4),('stageC',24.4,36.3),('stageD',36.3,52.7),('stageE',52.7,62.9),('stageF',62.9,69.5),('stageG',69.5,81.87)]
make_index('grippe',st,81.87,[],[2.0,5.8,10.2,16.9,20.9,26.0,30.9,33.3,38.0,42.8,45.0,49.0,54.4,57.0,60.0,65.0,66.3,67.6,70.0,76.9])
print('ok')
