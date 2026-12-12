import sys
sys.path.insert(0,'/tmp/claude-0/gen')
from libpan import *
from lib3 import L3
v=V('cyberattaque',('assets/beads.js','assets/abs.js','assets/cab.js','assets/wd.js'))
stage=mkstage(v)
LIB2=JSC+L3+r"""
      function win(c, x, y, w, h, title) { c.fillStyle = "#101c38"; rr(c, x, y, w, h, 14); c.fill(); c.fillStyle = "#1d2a4d"; rr(c, x, y, w, 44, 14); c.fill(); txt(c, title, x + 20, y + 30, "#c7d3f0", 20); c.fillStyle = "#2c4a85"; c.fillRect(x + 20, y + 66, 120, 20); c.fillStyle = "#4aa8ff"; c.fillRect(x + 20, y + 100, w - 40, 14); c.fillRect(x + 20, y + 124, w - 140, 14); c.fillRect(x + 20, y + 148, w - 90, 14); }
      function drawHook(p, t, o) {
        var c = p.c; base(c); var a = ease(seg(t, 1.0, 1.8)); A(c, a); win(c, 120, 90, 520, 260, "SITE PUBLIC"); R1(c);
        var e = ease(seg(t, 4.9, 5.6)); if (e > 0) { A(c, e); txt(c, "NE RÉPOND PLUS", 380, 430, "#ff5a5a", 44, "center"); c.strokeStyle = "#ff5a5a"; c.lineWidth = 6; c.beginPath(); c.arc(380, 280, 20, 0, 4.7); c.stroke(); R1(c); }
        var w = ease(seg(t, 7.7, 10.0)); if (w > 0) { var y = 600 - 420 * w; c.fillStyle = "rgba(74,168,255,0.55)"; c.fillRect(60, y, 640, 600 - y + 20); for (var i = 0; i < 9; i++) dot(c, 80 + i * 75, y + 4 + 6 * Math.sin(t * 3 + i), 14, "rgba(74,168,255,0.7)"); A(c, ease(seg(t, 8.3, 9.0))); txt(c, "SUBMERGÉ", 380, 560, "#fff", 44, "center"); R1(c); }
        var q = ease(seg(t, 11.0, 11.6)); if (q > 0) { A(c, q); txt(c, "?", 380, 80, "#ffc41a", 90, "center"); R1(c); }
        upd(p);
      }
      function drawSrv(p, t, o) {
        var c = p.c; base(c); laptop(c, 120, 250, 1.3, "#9fb8e8"); server(c, 600, 250, 1.4, "#38d27a", o.load);
        var a = ease(seg(t, 15.6, 16.4)); if (a > 0) { A(c, a); txt(c, "VISITEUR", 120, 360, "#c7d3f0", 22, "center"); txt(c, "SERVEUR", 600, 400, "#c7d3f0", 22, "center"); R1(c); }
        var r = seg(t, 20.0, 22.6); if (r > 0) { for (var i = 0; i < 4; i++) { var ph = (r * 2 + i * 0.25) % 1; A(c, 1); dot(c, 190 + ph * 340, 235 + (i % 2) * 20, 9, "#ffc41a"); R1(c); } txt(c, "UNE PAGE = UNE DEMANDE", 380, 520, "#ffc41a", 26, "center"); }
        var l = ease(seg(t, 22.8, 23.6)); if (l > 0) { A(c, l); c.strokeStyle = "#ff5a5a"; c.lineWidth = 5; c.setLineDash([10, 8]); c.beginPath(); c.moveTo(540, 140); c.lineTo(660, 140); c.stroke(); c.setLineDash([]); txt(c, "LIMITE", 600, 120, "#ff5a5a", 22, "center"); R1(c); }
        upd(p);
      }
      function drawSat(p, t, o) {
        var c = p.c; base(c); var n = ease(seg(t, 28.0, 33.4)); var load = Math.min(1, 0.2 + 0.85 * n);
        laptop(c, 90, 520, 1.0, "#9fb8e8"); server(c, 620, 250, 1.4, "#38d27a", load);
        var cnt = Math.floor(6 + 40 * n);
        for (var i = 0; i < cnt; i++) { var ph = ((t * 0.9 + i * 0.137) % 1), sx = 60 + (i * 53) % 120, sy = 100 + (i * 71) % 300; A(c, 1); dot(c, sx + ph * (540 - sx), sy + ph * (250 - sy), 7, "#ff8a5a"); R1(c); }
        var s = ease(seg(t, 33.6, 34.4)); if (s > 0) { A(c, s); txt(c, "SATURÉ", 620, 400, "#ff5a5a", 34, "center"); R1(c); }
        var v = ease(seg(t, 36.7, 37.5)); if (v > 0) { A(c, v); arrow(c, 150, 515, 450, 360, "#38d27a", 8); cross(c, 450, 345, 22); txt(c, "VRAIS VISITEURS BLOQUÉS", 380, 600, "#38d27a", 26, "center"); R1(c); }
        upd(p);
      }
      function drawBot(p, t, o) {
        var c = p.c; base(c);
        var a = ease(seg(t, 40.8, 41.6)) * (1 - ease(seg(t, 43.2, 43.6))); if (a > 0) { A(c, a); laptop(c, 380, 300, 1.6, "#9fb8e8"); txt(c, "1 SEUL ORDINATEUR", 380, 460, "#c7d3f0", 28, "center"); R1(c); }
        var m = ease(seg(t, 43.6, 44.4)); if (m > 0) { A(c, m); for (var i = 0; i < 12; i++) { var x = 90 + (i % 6) * 115, y = 210 + Math.floor(i / 6) * 130, k = ease(seg(t, 44.0 + i * 0.25, 44.4 + i * 0.25)); A(c, k); laptop(c, x, y, 0.55, k > 0.9 ? "#ff6a5a" : "#9fb8e8"); R1(c); } R1(c); }
        var at = ease(seg(t, 47.0, 47.8)); if (at > 0) { A(c, at); person(c, 380, 90, 0.8, "#ff5a5a"); c.strokeStyle = "#ff5a5a"; c.lineWidth = 2; c.setLineDash([6, 6]); for (var i = 0; i < 12; i += 2) { c.beginPath(); c.moveTo(380, 120); c.lineTo(90 + (i % 6) * 115, 180 + Math.floor(i / 6) * 130); c.stroke(); } c.setLineDash([]); R1(c); }
        var z = ease(seg(t, 50.6, 51.4)); if (z > 0) { A(c, z); txt(c, "RÉSEAU D'ORDINATEURS ZOMBIES", 380, 520, "#ff6a5a", 28, "center"); R1(c); }
        upd(p);
      }
      function drawDef(p, t, o) {
        var c = p.c; base(c);
        var f = ease(seg(t, 55.2, 56.0)); A(c, f); c.strokeStyle = "#38d27a"; c.lineWidth = 6; c.beginPath(); c.moveTo(250, 80); c.lineTo(250, 220); c.moveTo(250, 340); c.lineTo(250, 480); c.stroke(); c.fillStyle = "#38d27a"; c.beginPath(); c.moveTo(190, 220); c.lineTo(310, 220); c.lineTo(285, 340); c.lineTo(215, 340); c.closePath(); c.fill(); R1(c);
        var tr = ease(seg(t, 55.4, 57.5)); if (tr > 0) { var ph = (t * 0.8) % 1; for (var i = 0; i < 6; i++) { var yy = 100 + ((ph + i / 6) % 1) * 380; var red = i % 3 === 0; A(c, 1); dot(c, red ? 250 : 250 + 0, yy, 8, red ? "#ff5a5a" : "#38d27a"); if (red && yy > 215) { } R1(c); } txt(c, "TRAFIC ANORMAL", 30, 70, "#ffc41a", 22); }
        var x = ease(seg(t, 57.8, 58.6)); if (x > 0) { A(c, x); cross(c, 250, 195, 22); txt(c, "DEMANDES SUSPECTES FILTRÉES", 380, 560, "#ff5a5a", 24, "center"); R1(c); }
        var sv = ease(seg(t, 59.6, 60.4)); if (sv > 0) { A(c, sv); for (var i = 0; i < 3; i++) server(c, 470 + i * 110, 300, 0.7, "#38d27a", 0.4); txt(c, "CHARGE RÉPARTIE", 580, 480, "#38d27a", 24, "center"); R1(c); }
        upd(p);
      }
      function drawOther(p, t, o) {
        var c = p.c; base(c);
        var a = ease(seg(t, 64.6, 65.4)) * (1 - ease(seg(t, 69.2, 69.6))); if (a > 0) { A(c, a); c.fillStyle = "#4aa8ff"; rr(c, 280, 180, 200, 200, 24); c.fill(); txt(c, "DONNÉES", 380, 295, "#0b1426", 30, "center"); c.strokeStyle = "#ffc41a"; c.lineWidth = 12; c.strokeRect(335, 330, 90, 70); c.beginPath(); c.arc(380, 330, 30, 3.14, 6.28); c.stroke(); txt(c, "VOLÉES OU BLOQUÉES", 380, 470, "#ffc41a", 26, "center"); R1(c); }
        var b = ease(seg(t, 69.8, 70.6)); if (b > 0) { A(c, b); for (var i = 0; i < 3; i++) { laptop(c, 160 + i * 220, 280, 0.9, "#9fb8e8"); check(c, 160 + i * 220, 370, 18); } txt(c, "APPAREILS À JOUR", 380, 480, "#38d27a", 32, "center"); txt(c, "PAS DE ZOMBIES", 380, 540, "#c7d3f0", 24, "center"); R1(c); }
        upd(p);
      }
"""
chips=[NAME("name",0.4,14.0,"UN SITE QUI NE RÉPOND PLUS",'#e8503a'),S("c1",1.0,4.3,"DES CYBERATTAQUES AUX ÉTATS-UNIS",R),S("c2",4.8,7.5,"UN SITE NE RÉPOND PLUS",Y),S("c3",7.7,10.4,"IL N'EST PAS CASSÉ, IL EST SUBMERGÉ",BL),S("c4",10.8,14.0,"COMMENT LE RENDRE INACCESSIBLE ?",G)]
stage('stageA','ca',0,14.1,"CYBERATTAQUE",chips,pan(r"""
        drawHook(pf, t, {});"""),LIB2)
chips=[NAME("name",14.5,26.2,"D'ABORD, LE SERVEUR",'#ffc41a'),S("c1",15.6,19.9,"UN SITE VIT SUR UN SERVEUR",BL),S("c2",20.0,22.6,"CHAQUE PAGE = UNE DEMANDE",Y),S("c3",22.8,26.2,"UN NOMBRE LIMITÉ À LA FOIS",R)]
stage('stageB','cb',14.1,26.3,"LE SERVEUR",chips,pan(r"""
        drawSrv(pf, t, { load: 0.2 + 0.1 * Math.sin(t * 2) + 0.4 * ease(seg(t, 22.8, 25.0)) });"""),LIB2)
chips=[NAME("name",26.7,39.3,"ENSUITE, LA SATURATION",'#e8503a'),S("c1",27.8,33.5,"UN ÉNORME NOMBRE DE DEMANDES",Y),S("c2",33.6,36.5,"LE SERVEUR N'Y ARRIVE PLUS",R),S("c3",36.7,39.3,"LES VRAIS VISITEURS RESTENT DEHORS",BL)]
stage('stageC','cc',26.3,39.4,"LA SATURATION",chips,pan(r"""
        drawSat(pf, t, {});"""),LIB2)
chips=[NAME("name",39.8,53.6,"PUIS, LE NOMBRE",'#38d27a'),S("c1",40.8,43.3,"UN SEUL ORDINATEUR NE SUFFIT PAS",Y),S("c2",43.4,47.9,"DES MILLIERS D'APPAREILS INFECTÉS",R),S("c3",48.0,50.4,"SOUVENT SANS LE SAVOIR",BL),S("c4",50.5,53.6,"UN RÉSEAU D'ORDINATEURS ZOMBIES",G)]
stage('stageD','cd',39.4,53.7,"LE NOMBRE",chips,pan(r"""
        drawBot(pf, t, {});"""),LIB2)
chips=[NAME("name",54.1,62.6,"ENFIN, LA DÉFENSE",'#38d27a'),S("c1",55.0,57.5,"REPÉRER LE TRAFIC ANORMAL",Y),S("c2",57.6,59.8,"FILTRER LES DEMANDES SUSPECTES",R),S("c3",60.0,62.6,"RÉPARTIR LA CHARGE",G)]
stage('stageE','ce',53.7,62.7,"LA DÉFENSE",chips,pan(r"""
        drawDef(pf, t, {});"""),LIB2)
chips=[NAME("name",63.0,74.3,"ET TOI, QUE FAIRE ?",'#4aa8ff'),S("c1",64.4,69.2,"VOL OU BLOCAGE DE DONNÉES AUSSI",BL),S("c2",69.7,74.0,"GARDE TES APPAREILS À JOUR",G)]
stage('stageF','cf',62.7,74.4,"AUTRES ATTAQUES",chips,pan(r"""
        drawOther(pf, t, {});"""),LIB2)
chips=[S("s1",74.8,81.05,"UN SERVEUR LIMITÉ",BL,290),S("s2",76.3,81.05,"DES DEMANDES EN MASSE",Y,370),S("s3",77.8,81.05,"DES APPAREILS INFECTÉS",R,450)]
body=LIGHT+BASE+LIB2+r"""
      var pf = mkCP(5.2, 4.24, PW, PH); pf.m.position.set(0, 0.25, 0); scene.add(pf.m);
      function renderAt(t) {
        if (t < T0 - 0.05 || t > T1 + 0.05) return;
        cam(t, 0, 0, 15.5, 0);
        drawOther(pf, 0, {});
        renderer.render(scene, camera);
      }
"""
final_stage(v,'stageG','cg',74.4,85.96,("LE RÉSUMÉ",81.05),("ET TOI ?",81.2),chips,79.0,81.05,(81.2,"Tu as déjà vu un site<br>qui ne répondait plus ?"),81.9,82.1,83.51,84.29,body)
st=[('stageA',0,14.1),('stageB',14.1,26.3),('stageC',26.3,39.4),('stageD',39.4,53.7),('stageE',53.7,62.7),('stageF',62.7,74.4),('stageG',74.4,85.96)]
make_index('cyberattaque',st,85.96,[],[1.0,4.9,7.7,15.6,20.0,22.8,28.0,33.6,36.7,40.8,43.6,47.0,50.6,55.4,57.8,59.6,64.6,69.8,75.0,81.3])
print('ok')
