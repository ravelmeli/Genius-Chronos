import sys
sys.path.insert(0,'/tmp/claude-0/gen')
from libpan import *
from lib3 import L3
v=V('qrcode',('assets/beads.js','assets/abs.js','assets/cab.js','assets/wd.js'))
stage=mkstage(v)
LIB2=JSC+L3+r"""
      function hq(i, j) { var x = Math.sin(i * 12.9898 + j * 78.233) * 43758.5453; return (x - Math.floor(x)) > 0.5; }
      function finder(c, x, y, s, col) { c.fillStyle = col; c.fillRect(x, y, 7 * s, 7 * s); c.fillStyle = "#101c38"; c.fillRect(x + s, y + s, 5 * s, 5 * s); c.fillStyle = col; c.fillRect(x + 2 * s, y + 2 * s, 3 * s, 3 * s); }
      function qr(c, x, y, s, o) {
        var N = 21; c.fillStyle = "#f2f5ff"; c.fillRect(x - s, y - s, (N + 2) * s, (N + 2) * s);
        var D = o.data === undefined ? 1 : o.data;
        for (var i = 0; i < N; i++) for (var j = 0; j < N; j++) { var inF = (i < 8 && j < 8) || (i > 12 && j < 8) || (i < 8 && j > 12); if (inF) continue; if (hq(i, j)) { var k = (i * 7 + j * 13) % 21 / 21; if (k <= D) { c.fillStyle = "#0b1426"; c.fillRect(x + i * s, y + j * s, s, s); } } }
        var fc = o.fcol || "#0b1426";
        finder(c, x, y, s, fc); finder(c, x + 14 * s, y, s, fc); finder(c, x, y + 14 * s, s, fc);
        if (o.dmg > 0) { c.fillStyle = "#ff5a5a"; var n = Math.floor(o.dmg * 26); for (var q = 0; q < n; q++) { var a = Math.floor(hq(q, 3) ? (q * 5) % 21 : (q * 11) % 21), b = (q * 7 + 3) % 21; c.fillRect(x + a * s, y + b * s, s * 2, s * 2); } }
        if (o.logo > 0) { c.fillStyle = "#ffc41a"; rr(c, x + 7.5 * s, y + 7.5 * s, 6 * s, 6 * s, 10); c.fill(); txt(c, "LOGO", x + 10.5 * s, y + 11.2 * s, "#0b1426", s * 1.4, "center"); }
      }
      function drawHook(p, t, o) {
        var c = p.c; base(c); qr(c, 200, 120, 15, {});
        var m = ease(seg(t, 3.5, 4.5)); if (m > 0) { A(c, m); txt(c, "?", 380, 520, "#ffc41a", 70, "center"); R1(c); }
        upd(p);
      }
      function drawSquares(p, t, o) {
        var c = p.c; base(c); qr(c, 200, 120, 15, {});
        var a = ease(seg(t, 10.0, 11.0)); if (a > 0) { A(c, a); c.strokeStyle = "#ffc41a"; c.lineWidth = 6; [[200,120],[410,120],[200,330]].forEach(function (q) { c.strokeRect(q[0] - 6, q[1] - 6, 117, 117); }); txt(c, "3 GRANDS CARRÉS", 380, 90, "#ffc41a", 26, "center"); R1(c); }
        var b = ease(seg(t, 14.0, 15.0)); if (b > 0) { A(c, b); arrow(c, 80, 300, 190, 190, "#38d27a", 6); txt(c, "ORIENTATION", 110, 330, "#38d27a", 22, "center"); R1(c); }
        upd(p);
      }
      function drawBits(p, t, o) {
        var c = p.c; base(c); qr(c, 60, 140, 12, {});
        var k = ease(seg(t, 22.5, 24.0)); if (k > 0) { A(c, k); for (var i = 0; i < 6; i++) { var on = hq(i, 2); c.fillStyle = on ? "#f2f5ff" : "#0b1426"; c.strokeStyle = "#c7d3f0"; c.lineWidth = 3; c.fillRect(420 + i * 44, 200, 40, 40); c.strokeRect(420 + i * 44, 200, 40, 40); txt(c, on ? "1" : "0", 440 + i * 44, 280, "#ffc41a", 28, "center"); } txt(c, "NOIR / BLANC = BITS", 540, 170, "#c7d3f0", 22, "center"); R1(c); }
        var e = ease(seg(t, 28.0, 29.5)); if (e > 0) { A(c, e); arrow(c, 540, 310, 540, 400, "#ffc41a", 6); c.fillStyle = "#101c38"; rr(c, 400, 410, 300, 70, 14); c.fill(); txt(c, "exemple.fr/page", 550, 455, "#38d27a", 28, "center"); txt(c, "UNE ADRESSE", 550, 520, "#c7d3f0", 22, "center"); R1(c); }
        upd(p);
      }
      function drawErr(p, t, o) {
        var c = p.c; base(c);
        var d = ease(seg(t, 34.5, 37.0)); var logo = ease(seg(t, 44.0, 45.5));
        qr(c, 200, 140, 15, { dmg: ease(seg(t, 39.5, 42.0)) * 0.9, logo: logo });
        var a = ease(seg(t, 33.5, 34.5)); A(c, a); txt(c, "DONNÉES EN PLUS", 380, 100, "#ffc41a", 28, "center"); R1(c);
        var b = ease(seg(t, 40.0, 41.0)); if (b > 0) { A(c, b); txt(c, "≈ UN TIERS ABÎMÉ : ÇA SE LIT", 380, 590, "#38d27a", 24, "center"); R1(c); }
        upd(p);
      }
      function drawSafe(p, t, o) {
        var c = p.c; base(c);
        c.fillStyle = "#1d2230"; rr(c, 240, 80, 280, 500, 28); c.fill(); c.fillStyle = "#0e1c36"; rr(c, 256, 120, 248, 420, 12); c.fill();
        var a = ease(seg(t, 51.0, 52.0)); if (a > 0) { A(c, a); c.fillStyle = "#101c38"; rr(c, 270, 250, 220, 80, 14); c.fill(); txt(c, "ma-banque.fr", 380, 300, "#c7d3f0", 26, "center"); txt(c, "ADRESSE AFFICHÉE", 380, 215, "#ffc41a", 22, "center"); R1(c); }
        var b = ease(seg(t, 53.5, 54.5)); if (b > 0) { A(c, b); txt(c, "LIS-LA AVANT", 380, 400, "#38d27a", 24, "center"); txt(c, "D'OUVRIR", 380, 432, "#38d27a", 24, "center"); R1(c); }
        upd(p);
      }
"""
chips=[NAME("name",0.4,8.7,"UN CARRÉ NOIR ET BLANC",'#4aa8ff'),S("c1",1.0,5.0,"TU LE SCANNES : ÇA S'OUVRE",G),S("c2",5.2,8.7,"MÊME ABÎMÉ, ÇA MARCHE",Y)]
stage('stageA','qa',0,8.84,"QR CODE",chips,pan(r"""
        drawHook(pf, t, {});"""),LIB2)
chips=[NAME("name",9.2,20.9,"D'ABORD, LES CARRÉS",'#ffc41a'),S("c1",10.0,14.0,"3 GRANDS CARRÉS DANS LES COINS",Y),S("c2",14.1,20.9,"ILS DONNENT L'ORIENTATION",G)]
stage('stageB','qb',8.84,21.06,"LES CARRÉS",chips,pan(r"""
        drawSquares(pf, t, {});"""),LIB2)
chips=[NAME("name",21.4,32.3,"ENSUITE, LES DONNÉES",'#38d27a'),S("c1",22.5,27.5,"NOIR ET BLANC = DES BITS",BL),S("c2",28.0,32.3,"LES BITS FORMENT UNE ADRESSE",Y)]
stage('stageC','qc',21.06,32.48,"LES DONNÉES",chips,pan(r"""
        drawBits(pf, t, {});"""),LIB2)
chips=[NAME("name",32.9,49.7,"PUIS, LA CORRECTION D'ERREURS",'#4aa8ff'),S("c1",34.0,39.4,"DES DONNÉES EN PLUS",Y),S("c2",39.5,43.9,"UN TIERS ENDOMMAGÉ : OK",G),S("c3",44.0,49.7,"MÊME AVEC UN LOGO AU MILIEU",BL)]
stage('stageD','qd',32.48,49.9,"CORRECTION",chips,pan(r"""
        drawErr(pf, t, {});"""),LIB2)
chips=[NAME("name",50.3,58.3,"ENFIN, LA PRUDENCE",'#ff5a5a'),S("c1",51.0,53.4,"L'ADRESSE S'AFFICHE",Y),S("c2",53.5,58.3,"LIS-LA AVANT D'OUVRIR",R)]
stage('stageE','qe',49.9,58.52,"LA PRUDENCE",chips,pan(r"""
        drawSafe(pf, t, {});"""),LIB2)
chips=[S("s1",58.9,64.05,"3 CARRÉS POUR S'ORIENTER",BL,290),S("s2",60.3,64.05,"DES BITS POUR L'ADRESSE",Y,370),S("s3",61.6,64.05,"DES DONNÉES EN PLUS CONTRE LES ERREURS",G,450)]
body=LIGHT+BASE+LIB2+r"""
      var pf = mkCP(5.2, 4.24, PW, PH); pf.m.position.set(0, 0.25, 0); scene.add(pf.m);
      function renderAt(t) {
        if (t < T0 - 0.05 || t > T1 + 0.05) return;
        cam(t, 0, 0, 15.5, 0);
        drawHook(pf, 0, {});
        renderer.render(scene, camera);
      }
"""
final_stage(v,'stageF','qf',58.52,69.39,("LE RÉSUMÉ",64.05),("ET TOI ?",64.24),chips,62.4,64.05,(64.24,"Quel est le QR code que<br>tu as scanné le plus souvent ?"),64.96,65.16,66.77,67.69,body)
st=[('stageA',0,8.84),('stageB',8.84,21.06),('stageC',21.06,32.48),('stageD',32.48,49.9),('stageE',49.9,58.52),('stageF',58.52,69.39)]
make_index('qrcode',st,69.39,[],[1.0,3.5,10.0,14.0,22.5,28.0,34.5,39.5,44.0,51.0,53.5,58.9,64.3])
print('ok')
