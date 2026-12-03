import sys
sys.path.insert(0,'/tmp/claude-0/gen')
from libpan import *
v=V('crashtest',('assets/beads.js','assets/abs.js','assets/cab.js','assets/wd.js'))
stage=mkstage(v)
LIB2=JSC+r"""
      function car(c, x, y, crush, col) { var L = 300 - crush * 90; c.save(); c.translate(x, y);
        c.fillStyle = "#38d27a"; A(c, 0.9); rr(c, -150 + 140, -70, 160, 70, 14); c.fill(); R1(c);
        c.fillStyle = col; c.beginPath(); c.moveTo(-150, 0); c.lineTo(-150, -50); c.lineTo(-100, -62); c.lineTo(-40, -100); c.lineTo(60, -100); c.lineTo(110, -62); c.lineTo(150 - crush * 90, -50); c.lineTo(150 - crush * 90, 0); c.closePath(); c.fill();
        c.fillStyle = "#0b1426"; c.beginPath(); c.moveTo(-30, -92); c.lineTo(50, -92); c.lineTo(92, -62); c.lineTo(-30, -62); c.closePath(); c.fill();
        c.fillStyle = "#222"; [[-90, 5], [90 - crush * 70, 5]].forEach(function (w) { c.beginPath(); c.arc(w[0], w[1], 28, 0, 6.3); c.fill(); });
        if (crush > 0) { c.strokeStyle = "#ff5a5a"; c.lineWidth = 6; for (var i = 0; i < 3; i++) { c.beginPath(); c.moveTo(150 - crush * 90 - 6 * i, -45); c.lineTo(150 - crush * 90 - 22 - 6 * i, -22); c.lineTo(150 - crush * 90 - 4 * i, 0); c.stroke(); } }
        c.restore(); }
      function dummy(c, x, y, s) { c.save(); c.translate(x, y); c.fillStyle = "#f2c84a"; c.beginPath(); c.arc(0, -150 * s, 40 * s, 0, 6.3); c.fill(); c.fillRect(-12 * s, -112 * s, 24 * s, 24 * s); rr(c, -45 * s, -90 * s, 90 * s, 130 * s, 14 * s); c.fill(); c.fillRect(-45 * s, 40 * s, 90 * s, 28 * s); c.fillRect(0, 40 * s, 120 * s, 26 * s); c.fillRect(100 * s, 40 * s, 26 * s, 110 * s); c.restore(); }
      function drawCar(p, t, o) {
        var c = p.c; base(c);
        c.fillStyle = "#26324f"; c.fillRect(30, 470, 700, 40);
        c.fillStyle = "#8aa0d0"; c.fillRect(640, 300, 60, 170); c.fillStyle = "#5a6a90"; for (var i = 0; i < 4; i++) c.fillRect(640, 300 + i * 43, 60, 6);
        car(c, o.x, 462 - 6, o.crush, o.col || "#c7d3f0");
        if (o.cam > 0) { for (var k = 0; k < 2; k++) { var cx = 220 + k * 220, fl = (Math.floor(t * 6) % 2 === 0) ? 1 : 0.5; A(c, o.cam); c.fillStyle = "#e4e8f2"; rr(c, cx, 70, 90, 56, 8); c.fill(); c.fillStyle = "#0b1426"; c.beginPath(); c.arc(cx + 45, 98, 18, 0, 6.3); c.fill(); A(c, o.cam * fl * 0.7); c.strokeStyle = "#ffc41a"; c.lineWidth = 3; c.beginPath(); c.moveTo(cx + 45, 126); c.lineTo(o.x + 20 + k * 60, 380); c.stroke(); R1(c); } }
        if (o.gauge > 0) { A(c, o.gauge); c.fillStyle = "#14203e"; rr(c, 60, 70, 150, 40, 10); c.fill(); c.fillStyle = "#ffc41a"; rr(c, 60, 70, 150 * o.gauge * 0.6, 40, 10); c.fill(); txt(c, "VITESSE", 135, 140, "#c7d3f0", 24, "center"); R1(c); }
        if (o.bad > 0) { A(c, o.bad); c.fillStyle = "#14203e"; rr(c, 120, 80, 520, 50, 14); c.fill(); c.fillStyle = "#ff4d4d"; rr(c, 120, 80, 90 * o.bad, 50, 14); c.fill(); txt(c, "RÉSULTAT", 380, 66, "#c7d3f0", 28, "center"); R1(c); }
        if (o.q > 0) { A(c, o.q); txt(c, "?", 380, 230, "#ffc41a", 140, "center"); R1(c); }
        if (o.lbl && o.lbl[1] > 0) { A(c, o.lbl[1]); txt(c, o.lbl[0], o.lbl[2], o.lbl[3], o.lbl[4], 32, "center"); R1(c); }
        if (o.arrows > 0) { A(c, o.arrows); arrow(c, 560, 360, 440 + 20 * (1 - o.arrows), 360, "#ff8a2a", 12); R1(c); }
        upd(p);
      }
      function drawDummy(p, t, o) {
        var c = p.c; base(c); dummy(c, 330, 320, 1.3);
        var pts = [[330, 118, "TÊTE", 0], [330, 160, "COU", 1], [330, 270, "POITRINE", 2], [450, 470, "JAMBES", 3]];
        pts.forEach(function (q, i) { var a = ease(seg(o.s, i * 0.22, i * 0.22 + 0.2)); if (a <= 0) return; A(c, a); c.fillStyle = "#ff4d4d"; c.beginPath(); c.arc(q[0], q[1] + (i === 0 ? 14 : 0), 14 + 3 * Math.sin(t * 8), 0, 6.3); c.fill(); c.strokeStyle = "#ff4d4d"; c.lineWidth = 3; c.beginPath(); c.moveTo(q[0] + 14, q[1]); c.lineTo(560, q[1]); c.stroke(); txt(c, q[2], 570, q[1] + 8, "#ff9a9a", 26); R1(c); });
        upd(p);
      }
      function drawStars(p, t, o) {
        var c = p.c; base(c);
        var rows = [["TÊTE", 0.8], ["COU", 0.6], ["POITRINE", 0.7], ["JAMBES", 0.5]];
        rows.forEach(function (r, i) { var y = 140 + i * 80, a = ease(seg(o.m, i * 0.15, i * 0.15 + 0.5)); txt(c, r[0], 70, y + 12, "#c7d3f0", 28); c.fillStyle = "#14203e"; rr(c, 260, y - 14, 380, 34, 12); c.fill(); c.fillStyle = "#4aa8ff"; rr(c, 260, y - 14, Math.max(8, 380 * r[1] * a), 34, 12); c.fill(); });
        for (var s = 0; s < 5; s++) { var a = ease(seg(o.st, s * 0.12, s * 0.12 + 0.3)); var X = 150 + s * 115, Y = 500; c.fillStyle = s < 4 ? (a > 0 ? "#ffc41a" : "#2a3a60") : "#2a3a60"; c.beginPath(); for (var k = 0; k < 10; k++) { var r2 = k % 2 ? 22 : 48, an = -Math.PI / 2 + k * Math.PI / 5; c.lineTo(X + r2 * Math.cos(an), Y + r2 * Math.sin(an)); } c.closePath(); c.fill(); }
        upd(p);
      }
"""
chips=[NAME("name",0.3,7.5,"COMMENT ON TESTE UNE VOITURE",'#4aa8ff'),S("c1",0.7,4.4,"UNE VOITURE, UN TRÈS MAUVAIS RÉSULTAT",R),S("c2",4.6,7.5,"COMMENT MESURE-T-ON LA SÉCURITÉ ?",BL)]
stage('stageA','ta',0,7.6,"LE CRASH TEST",chips,pan(r"""
        drawCar(pf, t, { x: 320, crush: 0, bad: ease(seg(t, 2.5, 3.6)), q: ease(seg(t, 5.4, 5.9)) });"""),LIB2)
chips=[NAME("name",8.1,13.6,"LE CHOC",'#ffc41a'),S("c1",9.2,11.3,"VITESSE CONTRÔLÉE",Y),S("c2",11.5,13.6,"DES CAMÉRAS FILMENT TOUT",G)]
stage('stageB','tb',7.6,13.7,"LE CHOC",chips,pan(r"""
        drawCar(pf, t, { x: 320 + 165 * ease(seg(t, 8.8, 12.8)), crush: 0, gauge: ease(seg(t, 10.4, 11.0)), cam: ease(seg(t, 11.8, 12.3)) });"""),LIB2)
chips=[NAME("name",14.1,22.4,"LES MANNEQUINS",'#4aa8ff'),S("c1",15.4,18.6,"DES CAPTEURS DANS LES MANNEQUINS",Y),S("c2",18.7,22.4,"TÊTE, COU, POITRINE, JAMBES",G)]
stage('stageC','tc',13.7,22.5,"LES CAPTEURS",chips,pan(r"""
        drawDummy(pf, t, { s: seg(t, 18.3, 21.8) });"""),LIB2)
chips=[NAME("name",23.0,31.0,"LA STRUCTURE",'#ffc41a'),S("c1",24.4,28.0,"L'AVANT S'ÉCRASE : ÉNERGIE ABSORBÉE",Y),S("c2",28.1,31.0,"L'HABITACLE RESTE RIGIDE",G)]
stage('stageD','td',22.5,31.1,"LA STRUCTURE",chips,pan(r"""
        drawCar(pf, t, { x: 485, crush: ease(seg(t, 24.6, 26.0)), arrows: ease(seg(t, 25.4, 26.2)) * (1 - ease(seg(t, 27.4, 27.8))), lbl: t < 28.3 ? ["S'ÉCRASE", ease(seg(t, 25.4, 25.9)), 560, 250, "#ff9a9a"] : ["RIGIDE", ease(seg(t, 28.4, 28.9)), 400, 250, "#38d27a"] });"""),LIB2)
chips=[NAME("name",31.7,36.3,"LA NOTE",'#38d27a'),S("c1",32.9,35.4,"LES MESURES DEVIENNENT DES POINTS",Y),S("c2",35.5,36.3,"DES ÉTOILES",G)]
stage('stageE','te',31.1,36.4,"LA NOTE",chips,pan(r"""
        drawStars(pf, t, { m: seg(t, 32.4, 34.0), st: seg(t, 35.0, 36.2) });"""),LIB2)
chips=[S("s1",37.1,42.6,"UN CHOC CONTRÔLÉ",BL,290),S("s2",38.4,42.6,"DES MANNEQUINS QUI MESURENT",Y,370),S("s3",39.8,42.6,"S'ÉCRASE AU BON ENDROIT",G,450)]
body=LIGHT+BASE+LIB2+r"""
      var pf = mkCP(5.2, 4.24, PW, PH); pf.m.position.set(0, 0.25, 0); scene.add(pf.m);
      function renderAt(t) {
        if (t < T0 - 0.05 || t > T1 + 0.05) return;
        cam(t, 0, 0, 15.5, 0);
        drawCar(pf, t, { x: 485, crush: 0.8, arrows: 0 });
        renderer.render(scene, camera);
      }
"""
final_stage(v,'stageF','tf',36.4,48.81,("LE RÉSUMÉ",42.65),("ET TOI ?",42.8),chips,41.3,42.65,(42.65,"Tu regardes la note<br>de sécurité avant<br>d'acheter une voiture ?"),43.5,43.7,45.75,46.6,body)
st=[('stageA',0,7.6),('stageB',7.6,13.7),('stageC',13.7,22.5),('stageD',22.5,31.1),('stageE',31.1,36.4),('stageF',36.4,48.81)]
make_index('crashtest',st,48.81,[],[2.5,5.5,9.5,11.8,15.0,18.5,20.5,24.7,28.4,33.0,35.3,38.0,42.8])
print('ok')
