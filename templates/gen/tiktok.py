import sys
sys.path.insert(0,'/tmp/claude-0/gen')
from libpan import *
v=V('tiktok',('assets/beads.js','assets/abs.js','assets/cab.js','assets/wd.js'))
stage=mkstage(v)
LIB2=JSC+r"""
      var COLS = ["#e8503a", "#4aa8ff", "#ffc41a", "#38d27a", "#b26bff", "#ff7ac8"];
      function phone(c, x, y, s, scr) { c.fillStyle = "#1d2230"; rr(c, x - 60 * s, y - 110 * s, 120 * s, 220 * s, 14 * s); c.fill(); c.fillStyle = scr || "#0e1c36"; rr(c, x - 52 * s, y - 98 * s, 104 * s, 196 * s, 8 * s); c.fill(); }
      function vid(c, x, y, w, h, col, play) { c.fillStyle = col; rr(c, x, y, w, h, 10); c.fill(); if (play) { c.fillStyle = "rgba(255,255,255,0.9)"; c.beginPath(); c.moveTo(x + w * 0.4, y + h * 0.35); c.lineTo(x + w * 0.4, y + h * 0.65); c.lineTo(x + w * 0.62, y + h * 0.5); c.closePath(); c.fill(); } }
      function dot(c, x, y, r, col) { c.fillStyle = col; c.beginPath(); c.arc(x, y, r, 0, 6.3); c.fill(); }
      function drawFeed(p, t, o) {
        var c = p.c; base(c); phone(c, 380, 320, 2.1);
        c.save(); c.beginPath(); rr(c, 380 - 52 * 2.1, 320 - 98 * 2.1, 104 * 2.1, 196 * 2.1, 8 * 2.1); c.clip();
        var off = (t * 120) % 300; for (var i = -1; i < 4; i++) vid(c, 380 - 95, 320 - 205 + i * 300 + off, 190, 270, COLS[(i + 6 + Math.floor(t * 0.4)) % 6], true); c.restore();
        if (o.brain > 0) { A(c, o.brain); txt(c, "PENSÉES", 130, 330, "#e4e8f2", 28, "center"); c.strokeStyle = "#ff4d4d"; c.lineWidth = 12; c.beginPath(); c.moveTo(60, 270); c.lineTo(200, 390); c.moveTo(200, 270); c.lineTo(60, 390); c.stroke(); R1(c); }
        if (o.eye > 0) { A(c, o.eye); c.strokeStyle = "#38d27a"; c.lineWidth = 8; c.beginPath(); c.ellipse(640, 330, 70, 36, 0, 0, 6.3); c.stroke(); dot(c, 640, 330, 20, "#38d27a"); txt(c, "TES GESTES", 640, 410, "#38d27a", 26, "center"); R1(c); }
        if (o.q > 0) { A(c, o.q); txt(c, "?", 640, 160, "#ffc41a", 130, "center"); R1(c); }
        upd(p);
      }
      function drawTest(p, t, o) {
        var c = p.c; base(c); vid(c, 60, 250, 110, 150, "#e8503a", true);
        var N1 = 5, N2 = 18;
        for (var i = 0; i < N1; i++) { var a = ease(seg(o.g1, i * 0.08, i * 0.08 + 0.2)); if (a <= 0) continue; A(c, a); phone(c, 300, 140 + i * 90, 0.45, i < 3 && o.like > 0 ? "#38d27a" : "#0e1c36"); R1(c); }
        if (o.g1 > 0) { A(c, o.g1); c.strokeStyle = "#ffc41a"; c.lineWidth = 4; c.beginPath(); c.moveTo(170, 325); c.lineTo(260, 325); c.stroke(); R1(c); }
        if (o.like > 0) { A(c, o.like); txt(c, "♥ ♥ ♥", 400, 330, "#ff5a8a", 40); arrow(c, 440, 380, 520, 380, "#38d27a", 10); R1(c); }
        if (o.g2 > 0) { for (var j = 0; j < N2; j++) { var a2 = ease(seg(o.g2, j * 0.03, j * 0.03 + 0.15)); if (a2 <= 0) continue; A(c, a2); phone(c, 540 + (j % 4) * 55, 100 + Math.floor(j / 4) * 100, 0.32, "#38d27a"); R1(c); } }
        if (o.stop > 0) { A(c, o.stop); c.strokeStyle = "#ff4d4d"; c.lineWidth = 14; c.beginPath(); c.arc(420, 330, 70, 0, 6.3); c.moveTo(370, 280); c.lineTo(470, 380); c.stroke(); R1(c); }
        upd(p);
      }
      function drawSig(p, t, o) {
        var c = p.c; base(c);
        var rows = [["JUSQU'AU BOUT", 0.95, "#38d27a", 26.9], ["REVOIR", 0.8, "#38d27a", 28.1], ["PARTAGER", 0.7, "#4aa8ff", 29.0], ["COMMENTER", 0.6, "#4aa8ff", 29.8], ["ZAPPER VITE", 0.08, "#ff5a5a", 32.3]];
        rows.forEach(function (r, i) { var a = ease(seg(t, r[3], r[3] + 0.4)); if (a <= 0) return; var y = 90 + i * 70; A(c, a); txt(c, r[0], 40, y + 12, "#c7d3f0", 26); c.fillStyle = "#14203e"; rr(c, 300, y - 14, 400, 34, 12); c.fill(); c.fillStyle = r[2]; rr(c, 300, y - 14, Math.max(10, 400 * r[1] * a), 34, 12); c.fill(); R1(c); });
        var a2 = ease(seg(t, 35.5, 36.2)); if (a2 > 0) { A(c, a2); c.fillStyle = "#101c38"; rr(c, 40, 450, 680, 140, 18); c.fill(); txt(c, "TEMPS PASSÉ", 60, 495, "#ffc41a", 26); c.fillStyle = "#ffc41a"; rr(c, 280, 475, 420 * ease(seg(t, 36.0, 37.5)), 24, 10); c.fill(); txt(c, "J'AIME", 60, 550, "#ff5a8a", 26); c.fillStyle = "#ff5a8a"; rr(c, 280, 530, 110 * ease(seg(t, 37.0, 37.6)), 24, 10); c.fill(); R1(c); }
        upd(p);
      }
      function drawProf(p, t, o) {
        var c = p.c; base(c); dot(c, 380, 300, 52, "#4aa8ff"); txt(c, "TOI", 380, 312, "#fff", 30, "center");
        var tags = ["SPORT", "CUISINE", "MUSIQUE", "VOYAGE", "JEUX"];
        tags.forEach(function (g, i) { var a = ease(seg(t, 41.5 + i * 0.5, 41.9 + i * 0.5)); if (a <= 0) return; var an = -1.2 + i * 1.3, X = 380 + 190 * Math.cos(an), Y = 300 + 130 * Math.sin(an); A(c, a); c.strokeStyle = COLS[i]; c.lineWidth = 3; c.beginPath(); c.moveTo(380, 300); c.lineTo(X, Y); c.stroke(); c.fillStyle = COLS[i]; rr(c, X - 55, Y - 20, 110, 40, 16); c.fill(); txt(c, g, X, Y + 8, "#0b1426", 22, "center"); R1(c); });
        var oth = ease(seg(t, 44.7, 45.6)); if (oth > 0) { for (var k = 0; k < 14; k++) { var an2 = k * 0.45 + 0.3, rx = 330 + 40 * (k % 3), X2 = 380 + rx * Math.cos(an2) * 0.95, Y2 = 300 + 240 * Math.sin(an2) * 0.9; A(c, oth); dot(c, X2, Y2, 16, k % 3 === 0 ? "#38d27a" : "#6b7a9c"); R1(c); } }
        var sim = ease(seg(t, 47.2, 48.4)); if (sim > 0) { A(c, sim); c.strokeStyle = "#38d27a"; c.lineWidth = 4; for (var k = 0; k < 14; k += 3) { var an3 = k * 0.45 + 0.3, rx3 = 330 + 40 * (k % 3); c.beginPath(); c.moveTo(380, 300); c.lineTo(380 + rx3 * Math.cos(an3) * 0.95, 300 + 240 * Math.sin(an3) * 0.9); c.stroke(); } R1(c); }
        var vv = ease(seg(t, 49.6, 50.6)); if (vv > 0) { A(c, vv); vid(c, 340, 470, 80, 100, "#e8503a", true); arrow(c, 380, 465, 380, 360, "#ffc41a", 8); R1(c); }
        upd(p);
      }
      function drawLoop(p, t, o) {
        var c = p.c; base(c); var N = ["VIDÉOS", "SIGNAUX", "PROFIL"], cols = ["#e8503a", "#ffc41a", "#4aa8ff"];
        var P = [[380, 130], [590, 440], [170, 440]];
        for (var i = 0; i < 3; i++) { var a = P[i], b = P[(i + 1) % 3]; arrow(c, a[0] + (b[0] - a[0]) * 0.22, a[1] + (b[1] - a[1]) * 0.22, a[0] + (b[0] - a[0]) * 0.78, a[1] + (b[1] - a[1]) * 0.78, "#3d5a99", 8); }
        var ph = (t * 0.5) % 3; for (var i = 0; i < 3; i++) { var on = Math.abs(((ph - i + 1.5 + 3) % 3) - 1.5) < 0.6; c.fillStyle = cols[i]; A(c, on ? 1 : 0.55); rr(c, P[i][0] - 85, P[i][1] - 32, 170, 64, 18); c.fill(); R1(c); txt(c, N[i], P[i][0], P[i][1] + 9, "#0b1426", 26, "center"); }
        var m = ease(seg(t, 58.8, 59.8)); if (m > 0) { A(c, m); txt(c, "PLUS PRÉCIS", 380, 300, "#38d27a", 40, "center"); R1(c); }
        upd(p);
      }
"""
chips=[NAME("name",0.4,11.9,"COMMENT TIKTOK TE CONNAÎT",'#4aa8ff'),S("c1",1.4,4.4,"IL SEMBLE TE CONNAÎTRE",Y),S("c2",4.8,7.0,"TU N'AS RIEN ÉCRIT",R),S("c3",7.1,9.0,"COMMENT IL COMPREND ?",BL),S("c4",9.1,11.9,"IL OBSERVE CE QUE TU FAIS",G)]
stage('stageA','ta',0,12.0,"TIKTOK",chips,pan(r"""
        drawFeed(pf, t, { q: ease(seg(t, 7.2, 7.7)) * (1 - ease(seg(t, 9.0, 9.3))), brain: ease(seg(t, 9.2, 9.8)) * (1 - ease(seg(t, 10.2, 10.5))), eye: ease(seg(t, 10.4, 11.0)) });"""),LIB2)
chips=[NAME("name",12.4,23.0,"D'ABORD, LE TEST",'#ffc41a'),S("c1",13.7,16.5,"MONTRÉE À UN PETIT GROUPE",Y),S("c2",16.9,21.2,"LE SYSTÈME REGARDE LES RÉACTIONS",BL),S("c3",21.5,23.0,"SINON, ELLE S'ARRÊTE",R)]
stage('stageB','tb',12.0,23.2,"LE TEST",chips,pan(r"""
        drawTest(pf, t, { g1: ease(seg(t, 14.3, 15.8)), like: ease(seg(t, 17.2, 18.0)), g2: seg(t, 19.2, 20.8), stop: ease(seg(t, 21.8, 22.3)) });"""),LIB2)
chips=[NAME("name",23.5,39.2,"TES SIGNAUX",'#4aa8ff'),S("c1",25.1,30.5,"CHAQUE GESTE EST UN INDICE",Y),S("c2",30.7,32.1,"UN SIGNAL POSITIF",G),S("c3",32.2,34.9,"ZAPPER, C'EST UN SIGNAL AUSSI",R),S("c4",35.5,39.2,"LE TEMPS PASSÉ COMPTE BEAUCOUP",BL)]
stage('stageC','tc',23.2,39.3,"LES SIGNAUX",chips,pan(r"""
        drawSig(pf, t, {});"""),LIB2)
chips=[NAME("name",39.6,51.0,"LE PROFIL",'#38d27a'),S("c1",41.2,44.4,"UN PROFIL DE TES INTÉRÊTS",Y),S("c2",44.6,46.9,"COMPARÉ AUX AUTRES",BL),S("c3",47.0,50.9,"LES MÊMES GOÛTS : MÊME VIDÉO",G)]
stage('stageD','td',39.3,51.1,"LE PROFIL",chips,pan(r"""
        drawProf(pf, t, {});"""),LIB2)
chips=[NAME("name",51.4,61.7,"LA BOUCLE",'#ffc41a'),S("c1",53.3,58.4,"NOUVEAUX SIGNAUX : PROFIL AFFINÉ",Y),S("c2",58.7,61.7,"PLUS TU REGARDES, PLUS C'EST PRÉCIS",BL)]
stage('stageE','te',51.1,61.8,"LA BOUCLE",chips,pan(r"""
        drawLoop(pf, t, {});"""),LIB2)
chips=[S("s1",62.0,69.1,"UN TEST ET DES SIGNAUX",BL,290),S("s2",64.2,69.1,"UN PROFIL COMPARÉ",Y,370),S("s3",66.0,69.1,"UNE BOUCLE QUI S'AFFINE",G,450)]
body=LIGHT+BASE+LIB2+r"""
      var pf = mkCP(5.2, 4.24, PW, PH); pf.m.position.set(0, 0.25, 0); scene.add(pf.m);
      function renderAt(t) {
        if (t < T0 - 0.05 || t > T1 + 0.05) return;
        cam(t, 0, 0, 15.5, 0);
        drawFeed(pf, t, { q: 0, brain: 0, eye: 0 });
        renderer.render(scene, camera);
      }
"""
final_stage(v,'stageF','tf',61.8,74.8,("LE RÉSUMÉ",69.15),("ET TOI ?",69.3),chips,67.8,69.15,(69.15,"Quelle est la dernière<br>vidéo que tu as regardée<br>jusqu'au bout ?"),70.0,70.2,71.85,72.75,body)
st=[('stageA',0,12.0),('stageB',12.0,23.2),('stageC',23.2,39.3),('stageD',39.3,51.1),('stageE',51.1,61.8),('stageF',61.8,74.8)]
make_index('tiktok',st,74.8,[],[3.0,7.2,10.4,14.3,18.0,22.0,27.0,32.3,36.0,42.0,45.0,50.0,54.0,59.0,63.0,69.3])
print('ok')
