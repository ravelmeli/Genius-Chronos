import sys
sys.path.insert(0,'/tmp/claude-0/gen')
from libpan import *
v=V('batterie',('assets/beads.js','assets/abs.js','assets/cab.js','assets/wd.js'))
stage=mkstage(v)
LIB2=JSC+r"""
      function dot(c, x, y, r, col) { c.fillStyle = col; c.beginPath(); c.arc(x, y, r, 0, 6.3); c.fill(); }
      function cross(c, x, y, s) { c.strokeStyle = "#ff4d4d"; c.lineWidth = 12; c.beginPath(); c.moveTo(x - s, y - s); c.lineTo(x + s, y + s); c.moveTo(x + s, y - s); c.lineTo(x - s, y + s); c.stroke(); }
      function check(c, x, y, s) { c.strokeStyle = "#38d27a"; c.lineWidth = 10; c.beginPath(); c.moveTo(x - s, y); c.lineTo(x - s * 0.3, y + s * 0.7); c.lineTo(x + s, y - s * 0.7); c.stroke(); }
      function phone(c, x, y, s, scr) { c.fillStyle = "#1d2230"; rr(c, x - 60 * s, y - 110 * s, 120 * s, 220 * s, 14 * s); c.fill(); c.fillStyle = scr || "#0e1c36"; rr(c, x - 52 * s, y - 98 * s, 104 * s, 196 * s, 8 * s); c.fill(); }
      function flake(c, x, y, r) { c.strokeStyle = "#bfe3ff"; c.lineWidth = 3; for (var k = 0; k < 3; k++) { var a = k * 1.047; c.beginPath(); c.moveTo(x - r * Math.cos(a), y - r * Math.sin(a)); c.lineTo(x + r * Math.cos(a), y + r * Math.sin(a)); c.stroke(); } }
      function drawPhone(p, t, o) {
        var c = p.c; base(c);
        var cold = 1 - ease(seg(t, 7.0, 7.6)); 
        phone(c, 380, 300, 2.2, t < 4.3 ? "#0e1c36" : (t < 7.4 ? "#000" : "#0e1c36"));
        if (t < 4.3) { txt(c, "30 %", 380, 320, "#ffc41a", 60, "center"); }
        else if (t > 7.4) { txt(c, "30 %", 380, 320, "#38d27a", 60, "center"); }
        var f = ease(seg(t, 0.6, 1.4)) * (t < 7.0 ? 1 : 1 - ease(seg(t, 7.0, 7.6)));
        if (f > 0) { A(c, f); for (var i = 0; i < 7; i++) flake(c, (i * 113 + t * 25) % 740 + 10, (i * 97 + t * 40) % 600 + 10, 14); R1(c); }
        var w = ease(seg(t, 5.2, 5.8)) * (1 - ease(seg(t, 7.2, 7.6))); if (w > 0) { A(c, w); txt(c, "ÉTEINT", 380, 580, "#ff5a5a", 44, "center"); R1(c); }
        var h = ease(seg(t, 7.2, 8.0)); if (h > 0) { A(c, h); txt(c, "RÉCHAUFFÉ", 380, 580, "#38d27a", 40, "center"); R1(c); }
        upd(p);
      }
      function cell(c, ion, slow, t) {
        c.fillStyle = "#101c38"; rr(c, 40, 140, 680, 340, 16); c.fill();
        c.fillStyle = "#ff7ac8"; c.fillRect(60, 160, 60, 300); c.fillStyle = "#4aa8ff"; c.fillRect(640, 160, 60, 300);
        txt(c, "−", 90, 140, "#ff7ac8", 30, "center"); txt(c, "+", 670, 140, "#4aa8ff", 30, "center");
        for (var i = 0; i < 9; i++) { var ph = ((t * slow * 0.35 + i * 0.37) % 1); var x = 130 + ph * 500, y = 190 + (i % 5) * 62; dot(c, x, y, 12, ion); }
      }
      function drawCell(p, t, o) {
        var c = p.c; base(c); cell(c, "#ffc41a", 1.0, t);
        var a = ease(seg(t, 12.0, 12.8)); if (a > 0) { A(c, a); txt(c, "ÉLECTRODE", 90, 520, "#ff7ac8", 22, "center"); txt(c, "ÉLECTRODE", 670, 520, "#4aa8ff", 22, "center"); R1(c); }
        var b = ease(seg(t, 14.0, 14.8)); if (b > 0) { A(c, b); txt(c, "IONS", 380, 100, "#ffc41a", 34, "center"); R1(c); }
        var l = ease(seg(t, 16.0, 16.8)); if (l > 0) { A(c, l); txt(c, "LIQUIDE", 380, 525, "#c7d3f0", 30, "center"); R1(c); }
        var cu = ease(seg(t, 18.6, 19.4)); if (cu > 0) { A(c, cu); txt(c, "VOYAGE = COURANT", 380, 590, "#38d27a", 30, "center"); R1(c); }
        upd(p);
      }
      function drawCold(p, t, o) {
        var c = p.c; base(c); var sl = 1 - 0.75 * ease(seg(t, 24.4, 26.0)); cell(c, "#8fb8ff", sl, t);
        var a = ease(seg(t, 22.8, 23.6)); if (a > 0) { A(c, a); for (var i = 0; i < 6; i++) flake(c, 80 + i * 120, 70 + (i % 2) * 30, 16); R1(c); }
        var b = ease(seg(t, 24.4, 25.2)); if (b > 0) { A(c, b); c.fillStyle = "rgba(143,184,255,0.22)"; rr(c, 130, 170, 500, 290, 10); c.fill(); txt(c, "LIQUIDE PLUS ÉPAIS", 380, 545, "#8fb8ff", 30, "center"); R1(c); }
        var d = ease(seg(t, 28.0, 28.8)); if (d > 0) { A(c, d); txt(c, "IONS PLUS LENTS", 380, 592, "#ff5a5a", 30, "center"); R1(c); }
        upd(p);
      }
      function drawVolt(p, t, o) {
        var c = p.c; base(c);
        c.strokeStyle = "#3d5a99"; c.lineWidth = 4; c.beginPath(); c.moveTo(80, 60); c.lineTo(80, 500); c.lineTo(700, 500); c.stroke(); txt(c, "TENSION", 80, 45, "#c7d3f0", 22, "left"); txt(c, "TEMPS", 700, 540, "#c7d3f0", 22, "right");
        var th = ease(seg(t, 33.0, 33.8)); if (th > 0) { A(c, th); c.strokeStyle = "#ffc41a"; c.lineWidth = 3; c.setLineDash([10, 8]); c.beginPath(); c.moveTo(80, 400); c.lineTo(700, 400); c.stroke(); c.setLineDash([]); txt(c, "TÉLÉPHONE : « VIDE »", 700, 385, "#ffc41a", 22, "right"); R1(c); }
        var n = seg(t, 31.0, 34.0); A(c, 1); c.strokeStyle = "#38d27a"; c.lineWidth = 8; c.beginPath(); for (var i = 0; i <= 40; i++) { var q = i / 40; if (q > n) break; var x = 80 + q * 620, y = 120 + 140 * q; if (i == 0) c.moveTo(x, y); else c.lineTo(x, y); } c.stroke();
        var m = seg(t, 36.0, 38.4); if (m > 0) { c.strokeStyle = "#8fb8ff"; c.lineWidth = 8; c.beginPath(); for (var i = 0; i <= 40; i++) { var q = i / 40; if (q > m) break; var x = 80 + q * 620, y = 120 + 520 * q * q; if (y > 500) y = 500; if (i == 0) c.moveTo(x, y); else c.lineTo(x, y); } c.stroke(); txt(c, "FROID : CHUTE RAPIDE", 110, 470, "#8fb8ff", 24, "left"); }
        var e = ease(seg(t, 39.6, 40.4)); if (e > 0) { A(c, e); c.fillStyle = "#38d27a"; rr(c, 120, 560, 520, 34, 10); c.fill(); txt(c, "IL RESTE DE L'ÉNERGIE", 380, 586, "#0b1426", 22, "center"); R1(c); }
        upd(p);
      }
      function drawWarm(p, t, o) {
        var c = p.c; base(c); var sp = 0.25 + 0.75 * ease(seg(t, 43.8, 45.6)); cell(c, "#ffc41a", sp, t);
        var a = ease(seg(t, 43.8, 44.6)); if (a > 0) { A(c, a); dot(c, 380, 80, 36, "#ff8a1a"); for (var i = 0; i < 8; i++) { c.strokeStyle = "#ff8a1a"; c.lineWidth = 5; c.beginPath(); c.moveTo(380 + 48 * Math.cos(i * 0.785), 80 + 48 * Math.sin(i * 0.785)); c.lineTo(380 + 66 * Math.cos(i * 0.785), 80 + 66 * Math.sin(i * 0.785)); c.stroke(); } R1(c); }
        var b = ease(seg(t, 46.8, 47.6)); if (b > 0) { A(c, b); txt(c, "TENSION ↑", 200, 580, "#38d27a", 32, "center"); R1(c); }
        var d = ease(seg(t, 48.4, 49.2)); if (d > 0) { A(c, d); txt(c, "POURCENTAGE ↺", 540, 580, "#ffc41a", 32, "center"); R1(c); }
        var e = ease(seg(t, 51.0, 51.8)); if (e > 0) { A(c, e); txt(c, "PLUS DIFFICILE À SORTIR", 380, 520, "#c7d3f0", 26, "center"); R1(c); }
        upd(p);
      }
      function drawCharge(p, t, o) {
        var c = p.c; base(c); c.fillStyle = "#8fb8ff"; rr(c, 150, 130, 460, 260, 20); c.fill(); txt(c, "BATTERIE TRÈS FROIDE", 380, 270, "#0b1426", 28, "center");
        var a = ease(seg(t, 56.0, 56.8)); if (a > 0) { A(c, a); arrow(c, 380, 90, 380, 125, "#ffc41a", 10); txt(c, "CHARGE", 380, 70, "#ffc41a", 28, "center"); R1(c); }
        var b = ease(seg(t, 57.2, 58.0)); if (b > 0) { A(c, b); cross(c, 380, 260, 120); txt(c, "RISQUE DE L'ABÎMER", 380, 470, "#ff5a5a", 34, "center"); R1(c); }
        var d = ease(seg(t, 59.2, 60.0)); if (d > 0) { A(c, d); txt(c, "CHARGE LIMITÉE PAR CERTAINS APPAREILS", 380, 560, "#c7d3f0", 22, "center"); R1(c); }
        upd(p);
      }
      function drawTips(p, t, o) {
        var c = p.c; base(c);
        var R = [["POCHE INTÉRIEURE, PRÈS DU CORPS", 62.8, 1], ["PAS DANS LA VOITURE", 66.0, 0], ["PAS DANS UN SAC FROID", 67.4, 0], ["CHARGE APRÈS RETOUR À TEMPÉRATURE", 69.8, 1]];
        R.forEach(function (r, i) { var a = ease(seg(t, r[1], r[1] + 0.5)); if (a <= 0) return; var y = 60 + i * 130; A(c, a); c.fillStyle = "#101c38"; rr(c, 30, y, 700, 100, 16); c.fill(); if (r[2]) check(c, 80, y + 52, 22); else cross(c, 80, y + 50, 18); txt(c, r[0], 130, y + 60, "#e4e8f2", 24); R1(c); });
        upd(p);
      }
"""
chips=[NAME("name",0.4,10.2,"OÙ EST PASSÉE L'ÉNERGIE",'#4aa8ff'),S("c1",1.2,4.2,"IL FAIT FROID : 30 %, PUIS ÉTEINT",R),S("c2",4.5,7.4,"TU LE RÉCHAUFFES",Y),S("c3",7.6,10.2,"IL INDIQUE ENCORE DE LA BATTERIE",G)]
stage('stageA','ba',0,10.3,"BATTERIE",chips,pan(r"""
        drawPhone(pf, t, {});"""),LIB2)
chips=[NAME("name",10.6,21.3,"D'ABORD, LA BATTERIE",'#ffc41a'),S("c1",11.6,15.5,"LITHIUM-ION : DES IONS CHARGÉS",Y),S("c2",15.7,18.3,"ILS VOYAGENT ENTRE DEUX ÉLECTRODES",BL),S("c3",18.5,21.3,"CE VOYAGE PRODUIT LE COURANT",G)]
stage('stageB','bb',10.3,21.4,"LA BATTERIE",chips,pan(r"""
        drawCell(pf, t, {});"""),LIB2)
chips=[NAME("name",21.7,29.8,"ENSUITE, LE FROID",'#8fb8ff'),S("c1",23.0,26.4,"LE LIQUIDE DEVIENT PLUS ÉPAIS",BL),S("c2",26.6,28.6,"LES RÉACTIONS RALENTISSENT",Y),S("c3",28.7,29.8,"IONS PLUS LENTS",R)]
stage('stageC','bc',21.4,29.9,"LE FROID",chips,pan(r"""
        drawCold(pf, t, {});"""),LIB2)
chips=[NAME("name",30.2,42.7,"PUIS, LA RÉSISTANCE",'#ff5a5a'),S("c1",31.0,33.6,"PLUS DE MAL À FOURNIR DU COURANT",Y),S("c2",33.8,37.3,"LA TENSION CHUTE PLUS VITE",R),S("c3",37.6,42.7,"LE TÉLÉPHONE CROIT QU'ELLE EST VIDE",BL)]
stage('stageD','bd',29.9,42.8,"LA RÉSISTANCE",chips,pan(r"""
        drawVolt(pf, t, {});"""),LIB2)
chips=[NAME("name",43.2,54.0,"ENFIN, LE RÉCHAUFFEMENT",'#ffc41a'),S("c1",44.2,46.6,"LES IONS CIRCULENT MIEUX",Y),S("c2",46.8,50.9,"LA TENSION REMONTE",G),S("c3",51.1,54.0,"L'ÉNERGIE N'A PAS DISPARU",BL)]
stage('stageE','be',42.8,54.1,"LE RÉCHAUFFEMENT",chips,pan(r"""
        drawWarm(pf, t, {});"""),LIB2)
chips=[NAME("name",54.5,61.0,"LE RISQUE DU FROID",'#ff5a5a'),S("c1",55.6,57.0,"CHARGER TRÈS FROID",Y),S("c2",57.1,60.0,"PEUT ABÎMER LA BATTERIE",R),S("c3",60.1,61.0,"CHARGE LIMITÉE",BL)]
stage('stageF','bf',54.1,61.1,"LE RISQUE",chips,pan(r"""
        drawCharge(pf, t, {});"""),LIB2)
chips=[NAME("name",61.5,72.2,"QUE FAIRE ?",'#38d27a'),S("c1",62.6,65.4,"POCHE INTÉRIEURE",G),S("c2",65.6,68.2,"PAS VOITURE NI SAC FROID",R),S("c3",68.5,72.2,"CHARGE APRÈS RETOUR À TEMPÉRATURE",BL)]
stage('stageG','bg',61.1,72.3,"QUE FAIRE ?",chips,pan(r"""
        drawTips(pf, t, {});"""),LIB2)
chips=[S("s1",72.8,78.5,"DES IONS RALENTIS",BL,290),S("s2",74.0,78.5,"UNE BATTERIE QUI PEINE",Y,370),S("s3",75.4,78.5,"L'ÉNERGIE REVIENT AVEC LA CHALEUR",G,450)]
body=LIGHT+BASE+LIB2+r"""
      var pf = mkCP(5.2, 4.24, PW, PH); pf.m.position.set(0, 0.25, 0); scene.add(pf.m);
      function renderAt(t) {
        if (t < T0 - 0.05 || t > T1 + 0.05) return;
        cam(t, 0, 0, 15.5, 0);
        drawPhone(pf, 0, {});
        renderer.render(scene, camera);
      }
"""
final_stage(v,'stageH','bh',72.3,83.59,("LE RÉSUMÉ",78.6),("ET TOI ?",78.78),chips,77.2,78.6,(78.78,"Ton téléphone s'est déjà<br>éteint au froid ?"),79.5,79.7,80.8,82.05,body)
st=[('stageA',0,10.3),('stageB',10.3,21.4),('stageC',21.4,29.9),('stageD',29.9,42.8),('stageE',42.8,54.1),('stageF',54.1,61.1),('stageG',61.1,72.3),('stageH',72.3,83.59)]
make_index('batterie',st,83.59,[],[4.3,7.4,12.0,14.0,18.6,22.8,24.4,28.0,31.0,33.0,36.0,39.6,43.8,46.8,49.0,51.0,56.0,57.2,62.8,66.0,69.8,78.8])
print('ok')
