import sys
sys.path.insert(0,'/tmp/claude-0/gen')
from libpan import *
from lib3 import L3
v=V('nfc',('assets/beads.js','assets/abs.js','assets/cab.js','assets/wd.js'))
stage=mkstage(v)
LIB2=JSC+L3+r"""
      function coil(c, x, y, w, h, col, n) { c.strokeStyle = col; c.lineWidth = 5; for (var i = 0; i < n; i++) { var d = i * 14; rr(c, x + d, y + d, w - 2 * d, h - 2 * d, 10); c.stroke(); } }
      function chip(c, x, y, s, col) { c.fillStyle = col; rr(c, x, y, 54 * s, 54 * s, 8 * s); c.fill(); c.strokeStyle = "#0b1426"; c.lineWidth = 3; for (var i = 1; i < 4; i++) { c.beginPath(); c.moveTo(x + i * 13.5 * s, y + 6 * s); c.lineTo(x + i * 13.5 * s, y + 48 * s); c.moveTo(x + 6 * s, y + i * 13.5 * s); c.lineTo(x + 48 * s, y + i * 13.5 * s); c.stroke(); } }
      function card(c, x, y, w, h, col) { c.fillStyle = col; rr(c, x, y, w, h, 16); c.fill(); }
      function term(c, x, y, w, h) { c.fillStyle = "#1d2a4d"; rr(c, x, y, w, h, 20); c.fill(); c.fillStyle = "#0b1426"; rr(c, x + 24, y + 22, w - 48, h * 0.32, 10); c.fill(); for (var i = 0; i < 6; i++) { c.fillStyle = "#3d5a99"; rr(c, x + 30 + (i % 3) * ((w - 60) / 3), y + h * 0.55 + Math.floor(i / 3) * 34, (w - 60) / 3 - 10, 24, 6); c.fill(); } }
      function drawPay(p, t, o) {
        var c = p.c; base(c); term(c, 210, 360, 340, 220);
        var k = ease(seg(t, 0.8, 2.6)); card(c, 40 + 260 * k, 230 + 70 * k, 180, 112, "#4aa8ff"); chip(c, 60 + 260 * k, 255 + 70 * k, 0.9, "#ffc41a");
        var b = ease(seg(t, 2.8, 3.4)) * (1 - ease(seg(t, 3.7, 4.0))); if (b > 0) { A(c, b); txt(c, "BIP !", 380, 150, "#38d27a", 80, "center"); R1(c); }
        var n = ease(seg(t, 3.9, 4.6)); if (n > 0) { A(c, n); c.strokeStyle = "#c7d3f0"; c.lineWidth = 6; rr(c, 90, 70, 84, 44, 8); c.stroke(); c.fillStyle = "#c7d3f0"; c.fillRect(174, 84, 10, 16); cross(c, 132, 92, 40); txt(c, "PAS DE PILE", 132, 150, "#c7d3f0", 22, "center"); c.strokeStyle = "#c7d3f0"; c.lineWidth = 5; c.beginPath(); c.moveTo(580, 92); c.bezierCurveTo(600, 40, 640, 140, 680, 80); c.stroke(); cross(c, 630, 92, 40); txt(c, "PAS DE CÂBLE", 630, 150, "#c7d3f0", 22, "center"); R1(c); }
        var q = ease(seg(t, 7.0, 7.6)); if (q > 0) { A(c, q); txt(c, "?", 380, 110, "#ffc41a", 110, "center"); R1(c); }
        upd(p);
      }
      function drawInside(p, t, o) {
        var c = p.c; base(c);
        var a = ease(seg(t, 8.8, 9.6)); A(c, a); card(c, 40, 130, 330, 220, "#2c4a85"); txt(c, "CARTE", 205, 110, "#c7d3f0", 24, "center"); R1(c);
        var b = ease(seg(t, 10.0, 10.8)); if (b > 0) { A(c, b); chip(c, 80, 205, 1.3, "#ffc41a"); txt(c, "PUCE", 115, 400, "#ffc41a", 24, "center"); R1(c); }
        var d = ease(seg(t, 11.2, 12.2)); if (d > 0) { A(c, d); coil(c, 60, 150, 290, 180, "#38d27a", 4); txt(c, "ANTENNE EN BOBINE", 205, 440, "#38d27a", 24, "center"); R1(c); }
        var e = ease(seg(t, 14.0, 14.8)); if (e > 0) { A(c, e); term(c, 440, 130, 260, 300); coil(c, 462, 330, 216, 92, "#38d27a", 3); txt(c, "TERMINAL", 570, 110, "#c7d3f0", 24, "center"); R1(c); }
        upd(p);
      }
      function drawField(p, t, o) {
        var c = p.c; base(c); term(c, 200, 440, 360, 150); coil(c, 240, 470, 280, 70, "#38d27a", 2);
        var f = ease(seg(t, 17.4, 18.2)); if (f > 0) { A(c, f * 0.9); for (var i = 0; i < 4; i++) { var ph = ((t * 0.9 + i / 4) % 1); c.strokeStyle = "rgba(74,168,255," + (0.8 - 0.7 * ph) + ")"; c.lineWidth = 5; c.beginPath(); c.ellipse(380, 470 - 130 * ph, 150 + 40 * ph, 30 + 20 * ph, 0, 0, 6.3); c.stroke(); } txt(c, "CHAMP MAGNÉTIQUE QUI VARIE", 380, 50, "#4aa8ff", 24, "center"); R1(c); }
        var k = ease(seg(t, 18.6, 19.4)); card(c, 230, 130, 300, 170, "#2c4a85"); coil(c, 250, 148, 260, 134, "#38d27a", 3);
        var cu = ease(seg(t, 21.0, 21.8)); if (cu > 0) { A(c, cu); for (var i = 0; i < 6; i++) { var ph = ((t * 0.7 + i / 6) % 1) * 4, X, Y; if (ph < 1) { X = 250 + 260 * ph; Y = 148; } else if (ph < 2) { X = 510; Y = 148 + 134 * (ph - 1); } else if (ph < 3) { X = 510 - 260 * (ph - 2); Y = 282; } else { X = 250; Y = 282 - 134 * (ph - 3); } dot(c, X, Y, 7, "#ffc41a"); } txt(c, "COURANT", 380, 110, "#ffc41a", 28, "center"); R1(c); }
        var ind = ease(seg(t, 25.4, 26.2)); if (ind > 0) { A(c, ind); txt(c, "INDUCTION", 100, 200, "#38d27a", 30, "center"); R1(c); }
        var g = ease(seg(t, 27.2, 28.0)); if (g > 0) { A(c, g); dot(c, 380, 215, 52, "rgba(255,196,26,0.35)"); chip(c, 353, 188, 1.0, "#ffc41a"); txt(c, "PUCE ALLUMÉE", 380, 330, "#ffc41a", 22, "center"); R1(c); }
        upd(p);
      }
      function drawTalk(p, t, o) {
        var c = p.c; base(c); card(c, 40, 190, 240, 170, "#2c4a85"); coil(c, 56, 206, 208, 138, "#38d27a", 3); chip(c, 120, 245, 1.0, "#ffc41a"); term(c, 480, 150, 240, 300);
        var a = ease(seg(t, 32.9, 33.7)); if (a > 0) { A(c, a); c.strokeStyle = "#4aa8ff"; c.lineWidth = 6; c.beginPath(); for (var x = 290; x <= 470; x += 4) { var amp = 14 + 12 * Math.sin(t * 4 + x * 0.05) * (t > 33.0 ? 1 : 0); var y = 275 + amp * Math.sin(x * 0.18 + t * 12); if (x == 290) c.moveTo(x, y); else c.lineTo(x, y); } c.stroke(); txt(c, "LA PUCE MODIFIE LE CHAMP", 380, 130, "#ffc41a", 24, "center"); R1(c); }
        var d = ease(seg(t, 36.5, 37.3)); if (d > 0) { A(c, d); txt(c, "LE TERMINAL DÉTECTE", 600, 490, "#38d27a", 24, "center"); txt(c, "LES VARIATIONS", 600, 524, "#38d27a", 24, "center"); R1(c); }
        var r = ease(seg(t, 40.4, 41.2)); if (r > 0) { A(c, r); c.strokeStyle = "#ffc41a"; c.lineWidth = 5; c.beginPath(); c.moveTo(280, 520); c.lineTo(480, 520); c.moveTo(280, 505); c.lineTo(280, 535); c.moveTo(480, 505); c.lineTo(480, 535); c.stroke(); txt(c, "QUELQUES CM", 380, 565, "#ffc41a", 26, "center"); R1(c); }
        upd(p);
      }
      function drawSecure(p, t, o) {
        var c = p.c; base(c);
        var R = [["PAIEMENT 1", "CODE  7K2", 44.4, "#38d27a"], ["PAIEMENT 2", "CODE  Q9X", 46.2, "#38d27a"]];
        R.forEach(function (r, i) { var a = ease(seg(t, r[2], r[2] + 0.5)); if (a <= 0) return; A(c, a); c.fillStyle = "#101c38"; rr(c, 40, 50 + i * 85, 680, 70, 14); c.fill(); txt(c, r[0], 70, 95 + i * 85, "#c7d3f0", 26); txt(c, r[1], 690, 95 + i * 85, r[3], 30, "right"); R1(c); });
        var cp = ease(seg(t, 48.9, 49.6)); if (cp > 0) { A(c, cp); c.fillStyle = "#101c38"; rr(c, 40, 220, 680, 70, 14); c.fill(); txt(c, "PAIEMENT COPIÉ", 70, 265, "#c7d3f0", 26); txt(c, "CODE  7K2", 560, 265, "#ff5a5a", 30, "right"); cross(c, 650, 255, 20); R1(c); }
        var ph = ease(seg(t, 51.4, 52.2)); if (ph > 0) { A(c, ph); c.fillStyle = "#1d2230"; rr(c, 60, 330, 150, 250, 20); c.fill(); c.fillStyle = "#0e1c36"; rr(c, 72, 352, 126, 206, 10); c.fill(); txt(c, "N° RÉEL", 380, 410, "#ff5a5a", 28, "center"); cross(c, 560, 400, 0); c.strokeStyle = "#ff5a5a"; c.lineWidth = 6; c.beginPath(); c.moveTo(300, 380); c.lineTo(460, 380); c.stroke(); var s2 = ease(seg(t, 53.4, 54.2)); A(c, s2); txt(c, "NUMÉRO DE SUBSTITUTION", 500, 520, "#38d27a", 28, "center"); arrow(c, 220, 470, 270, 505, "#38d27a", 8); R1(c); }
        upd(p);
      }
      function drawRange(p, t, o) {
        var c = p.c; base(c); term(c, 40, 190, 180, 260);
        var a = ease(seg(t, 58.2, 59.0)); if (a > 0) { A(c, a); c.strokeStyle = "#4aa8ff"; c.lineWidth = 8; c.beginPath(); for (var i = 0; i <= 40; i++) { var q = i / 40, x = 240 + q * 460, y = 120 + 280 * (1 - Math.exp(-3 * q)) ; if (i == 0) c.moveTo(x, y); else c.lineTo(x, y); } c.stroke(); txt(c, "CHAMP", 240, 100, "#4aa8ff", 22); txt(c, "DISTANCE", 700, 450, "#c7d3f0", 22, "right"); R1(c); }
        var n = ease(seg(t, 60.6, 61.4)); if (n > 0) { A(c, n); card(c, 260, 480, 110, 70, "#38d27a"); txt(c, "PROCHE : OK", 315, 590, "#38d27a", 22, "center"); R1(c); }
        var f = ease(seg(t, 63.6, 64.4)); if (f > 0) { A(c, f); card(c, 560, 480, 110, 70, "#ff5a5a"); cross(c, 615, 515, 22); txt(c, "LOIN : RIEN", 615, 590, "#ff5a5a", 22, "center"); R1(c); }
        upd(p);
      }
"""
chips=[NAME("name",0.4,8.4,"CARTE SANS PILE ET SANS CÂBLE",'#4aa8ff'),S("c1",1.0,3.4,"TU POSES TA CARTE : BIP",G),S("c2",3.6,6.6,"PAS DE PILE, PAS DE CÂBLE",Y),S("c3",6.8,8.4,"COMMENT FAIT-ELLE ?",R)]
stage('stageA','na',0,8.5,"SANS CONTACT",chips,pan(r"""
        drawPay(pf, t, {});"""),LIB2)
chips=[NAME("name",8.9,16.1,"D'ABORD, L'ANTENNE",'#ffc41a'),S("c1",9.8,13.0,"UNE PUCE ET UNE ANTENNE EN BOBINE",Y),S("c2",13.2,16.1,"LE TERMINAL EN A UNE AUSSI",BL)]
stage('stageB','nb',8.5,16.24,"L'ANTENNE",chips,pan(r"""
        drawInside(pf, t, {});"""),LIB2)
chips=[NAME("name",16.6,31.4,"ENSUITE, L'ÉNERGIE",'#38d27a'),S("c1",17.4,20.7,"UN CHAMP MAGNÉTIQUE QUI VARIE VITE",BL),S("c2",20.8,25.3,"UN COURANT APPARAÎT DANS LA BOBINE",Y),S("c3",25.4,26.9,"C'EST L'INDUCTION",G),S("c4",27.0,31.3,"LA PUCE SE RÉVEILLE : PAS DE PILE",R)]
stage('stageC','nc',16.24,31.54,"L'ÉNERGIE",chips,pan(r"""
        drawField(pf, t, {});"""),LIB2)
chips=[NAME("name",31.9,42.8,"PUIS, LA CONVERSATION",'#4aa8ff'),S("c1",32.9,36.4,"LA PUCE MODIFIE LE CHAMP",Y),S("c2",36.5,40.2,"LE TERMINAL DÉTECTE LES VARIATIONS",BL),S("c3",40.3,42.8,"QUELQUES CENTIMÈTRES SEULEMENT",G)]
stage('stageD','nd',31.54,42.98,"LA CONVERSATION",chips,pan(r"""
        drawTalk(pf, t, {});"""),LIB2)
chips=[NAME("name",43.3,57.5,"ENFIN, LA SÉCURITÉ",'#ff5a5a'),S("c1",44.3,48.2,"UN CODE UNIQUE PAR PAIEMENT",Y),S("c2",48.6,51.2,"UN CODE COPIÉ NE SERT QU'UNE FOIS",R),S("c3",51.4,57.4,"TÉLÉPHONE : NUMÉRO DE SUBSTITUTION",BL)]
stage('stageE','ne',42.98,57.7,"LA SÉCURITÉ",chips,pan(r"""
        drawSecure(pf, t, {});"""),LIB2)
chips=[NAME("name",58.0,66.6,"POURQUOI QUELQUES CENTIMÈTRES ?",'#ffc41a'),S("c1",60.4,63.3,"LE CHAMP FAIBLIT VITE",Y),S("c2",63.4,66.6,"LA CARTE DOIT ÊTRE TRÈS PROCHE",G)]
stage('stageF','nf',57.7,66.78,"LA PORTÉE",chips,pan(r"""
        drawRange(pf, t, {});"""),LIB2)
chips=[S("s1",67.2,72.65,"UNE BOBINE QUI CAPTE",BL,290),S("s2",68.6,72.65,"UNE PUCE QUI S'ALIMENTE",Y,370),S("s3",69.9,72.65,"UN CODE DIFFÉRENT À CHAQUE FOIS",G,450)]
body=LIGHT+BASE+LIB2+r"""
      var pf = mkCP(5.2, 4.24, PW, PH); pf.m.position.set(0, 0.25, 0); scene.add(pf.m);
      function renderAt(t) {
        if (t < T0 - 0.05 || t > T1 + 0.05) return;
        cam(t, 0, 0, 15.5, 0);
        drawPay(pf, 0, {});
        renderer.render(scene, camera);
      }
"""
final_stage(v,'stageG','ng',66.78,78.24,("LE RÉSUMÉ",72.65),("ET TOI ?",72.8),chips,71.0,72.65,(72.8,"Tu paies plus souvent<br>avec ta carte<br>ou ton téléphone ?"),73.5,73.7,75.71,76.71,body)
st=[('stageA',0,8.5),('stageB',8.5,16.24),('stageC',16.24,31.54),('stageD',31.54,42.98),('stageE',42.98,57.7),('stageF',57.7,66.78),('stageG',66.78,78.24)]
make_index('nfc',st,78.24,[],[1.0,2.8,3.9,7.0,9.8,14.0,17.4,21.0,25.4,27.2,32.9,36.5,40.4,44.4,48.9,51.4,58.2,60.6,63.6,67.2,72.9])
print('ok')
