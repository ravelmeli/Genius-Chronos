import sys
sys.path.insert(0,'/tmp/claude-0/gen')
from libpan import *
from lib3 import L3
v=V('captcha',('assets/beads.js','assets/abs.js','assets/cab.js','assets/wd.js'))
stage=mkstage(v)
LIB2=JSC+L3+r"""
      function cbox(c, x, y, chk) { c.fillStyle = "#f2f5ff"; rr(c, x, y, 420, 90, 14); c.fill(); c.strokeStyle = "#3d5a99"; c.lineWidth = 5; rr(c, x + 24, y + 24, 42, 42, 6); c.stroke(); if (chk > 0) { c.strokeStyle = "#38d27a"; c.lineWidth = 8; c.beginPath(); c.moveTo(x + 30, y + 46); c.lineTo(x + 42, y + 60); c.lineTo(x + 66, y + 28); c.stroke(); } txt(c, "JE NE SUIS PAS UN ROBOT", x + 82, y + 56, "#0b1426", 22); }
      function cursor(c, x, y) { c.fillStyle = "#ffc41a"; c.beginPath(); c.moveTo(x, y); c.lineTo(x, y + 34); c.lineTo(x + 10, y + 26); c.lineTo(x + 20, y + 44); c.lineTo(x + 27, y + 40); c.lineTo(x + 17, y + 23); c.lineTo(x + 30, y + 22); c.closePath(); c.fill(); }
      function drawHook(p, t, o) {
        var c = p.c; base(c);
        var k = ease(seg(t, 1.0, 2.6)); var chk = ease(seg(t, 2.6, 3.0));
        cbox(c, 170, 260, chk); cursor(c, 600 - 410 * k, 420 - 140 * k);
        var m = ease(seg(t, 5.5, 6.5)); if (m > 0) { A(c, m); txt(c, "?", 380, 200, "#ffc41a", 90, "center"); R1(c); }
        var r = ease(seg(t, 3.3, 4.3)); if (r > 0) { A(c, r); txt(c, "UN ROBOT SAIT CLIQUER", 380, 440, "#ff5a5a", 26, "center"); R1(c); }
        upd(p);
      }
      function wob(i) { return Math.sin(i * 1.7) * 14 + Math.sin(i * 4.1) * 8; }
      function drawMove(p, t, o) {
        var c = p.c; base(c);
        var a = ease(seg(t, 10.0, 11.0)); if (a > 0) { A(c, a); txt(c, "LE SITE OBSERVE TON GESTE", 380, 70, "#c7d3f0", 26, "center"); R1(c); }
        var h = ease(seg(t, 14.2, 16.5)); if (h > 0) { c.strokeStyle = "#38d27a"; c.lineWidth = 5; c.beginPath(); for (var i = 0; i <= 40; i++) { var q = i / 40; if (q > h) break; var x = 50 + 300 * q, y = 160 + 180 * q + wob(i) * (1 - 0.4 * q) + 30 * Math.sin(q * 5); if (i == 0) c.moveTo(x, y); else c.lineTo(x, y); } c.stroke(); A(c, Math.min(1, h * 2)); txt(c, "HUMAIN : HÉSITE, TREMBLE", 200, 440, "#38d27a", 22, "center"); R1(c); }
        var r = ease(seg(t, 16.9, 19.0)); if (r > 0) { c.strokeStyle = "#ff5a5a"; c.lineWidth = 5; c.beginPath(); c.moveTo(430, 160); c.lineTo(430 + 280 * r, 160 + 180 * r); c.stroke(); A(c, Math.min(1, r * 2)); txt(c, "PROGRAMME : DROIT", 570, 440, "#ff5a5a", 22, "center"); txt(c, "TOUJOURS PAREIL", 570, 472, "#ff5a5a", 22, "center"); R1(c); }
        upd(p);
      }
      function drawCtx(p, t, o) {
        var c = p.c; base(c); cbox(c, 170, 250, 0);
        var S = [["NAVIGATEUR", 120, 140, 24.5], ["COOKIES", 640, 140, 25.4], ["PROVENANCE", 380, 470, 26.3]];
        var ar = ease(seg(t, 21.9, 22.9)); if (ar > 0) { A(c, ar); txt(c, "SIGNAUX AUTOUR DU CLIC", 380, 60, "#c7d3f0", 24, "center"); R1(c); }
        S.forEach(function (s) { var a = ease(seg(t, s[3], s[3] + 0.8)); if (a > 0) { A(c, a); c.fillStyle = "#101c38"; rr(c, s[1] - 90, s[2] - 28, 180, 56, 12); c.fill(); txt(c, s[0], s[1], s[2] + 8, "#ffc41a", 22, "center"); arrow(c, s[1], s[2] + (s[2] > 300 ? -30 : 30), 380, s[2] > 300 ? 345 : 245, "#4aa8ff", 5); R1(c); } });
        var g = ease(seg(t, 28.6, 29.6)); if (g > 0) { A(c, g); txt(c, "+ OU − DE CONFIANCE", 380, 600, "#38d27a", 24, "center"); R1(c); }
        upd(p);
      }
      function drawScore(p, t, o) {
        var c = p.c; base(c);
        var a = ease(seg(t, 33.2, 34.4)); if (a > 0) { A(c, a); c.fillStyle = "#101c38"; rr(c, 80, 140, 600, 40, 20); c.fill(); var gr = c.createLinearGradient(80, 0, 680, 0); gr.addColorStop(0, "#ff5a5a"); gr.addColorStop(1, "#38d27a"); c.fillStyle = gr; rr(c, 84, 144, 592, 32, 16); c.fill(); txt(c, "ROBOT", 80, 215, "#ff5a5a", 22); txt(c, "HUMAIN", 680, 215, "#38d27a", 22, "right"); var nx = 80 + 600 * (0.5 + 0.38 * ease(seg(t, 34.8, 37.0)) - 0.62 * ease(seg(t, 39.0, 40.4))); dot(c, nx, 160, 16, "#ffc41a"); txt(c, "NOTE", nx, 110, "#ffc41a", 22, "center"); R1(c); }
        var g = ease(seg(t, 37.2, 38.6)); if (g > 0 && t < 39.0) { A(c, g); txt(c, "NOTE BONNE : TU PASSES", 380, 330, "#38d27a", 30, "center"); R1(c); }
        var d = ease(seg(t, 39.4, 40.6)); if (d > 0) { A(c, d); txt(c, "NOTE DOUTEUSE : UN TEST EN PLUS", 380, 290, "#ffc41a", 24, "center"); R1(c); }
        var gi = ease(seg(t, 42.2, 43.6)); if (gi > 0) { A(c, gi); for (var i = 0; i < 9; i++) { var X = 270 + (i % 3) * 78, Y = 320 + Math.floor(i / 3) * 78; c.fillStyle = "#2c4a85"; rr(c, X, Y, 70, 70, 8); c.fill(); if (i % 2 == 0) { c.strokeStyle = "#c7d3f0"; c.lineWidth = 4; c.beginPath(); c.arc(X + 18, Y + 46, 11, 0, 6.3); c.arc(X + 52, Y + 46, 11, 0, 6.3); c.stroke(); c.beginPath(); c.moveTo(X + 18, Y + 46); c.lineTo(X + 34, Y + 24); c.lineTo(X + 52, Y + 46); c.stroke(); } else { c.fillStyle = "#38d27a"; c.beginPath(); c.arc(X + 35, Y + 35, 14, 0, 6.3); c.fill(); } } R1(c); }
        upd(p);
      }
      function drawRace(p, t, o) {
        var c = p.c; base(c);
        c.strokeStyle = "#3d5a99"; c.lineWidth = 3; c.beginPath(); c.moveTo(70, 110); c.lineTo(70, 400); c.lineTo(700, 400); c.stroke();
        var a = ease(seg(t, 46.9, 48.0)); if (a > 0) { A(c, a); c.strokeStyle = "#38d27a"; c.lineWidth = 6; c.beginPath(); c.moveTo(70, 160); c.lineTo(70 + 630 * a, 160); c.stroke(); txt(c, "HUMAINS : TESTS FACILES", 380, 140, "#38d27a", 22, "center"); R1(c); }
        var b = ease(seg(t, 49.7, 51.3)); if (b > 0) { c.strokeStyle = "#ff5a5a"; c.lineWidth = 6; c.beginPath(); for (var i = 0; i <= 30; i++) { var q = i / 30; if (q > b) break; var x = 70 + 630 * q, y = 380 - 200 * q * q; if (i == 0) c.moveTo(x, y); else c.lineTo(x, y); } c.stroke(); A(c, Math.min(1, b * 2)); txt(c, "PROGRAMMES : ILS PROGRESSENT", 380, 435, "#ff5a5a", 22, "center"); R1(c); }
        var d = ease(seg(t, 51.4, 52.6)); if (d > 0) { A(c, d); txt(c, "LES SITES CHANGENT LEURS TESTS", 380, 480, "#ffc41a", 24, "center"); R1(c); }
        var e = ease(seg(t, 53.6, 55.4)); if (e > 0) { A(c, e); c.fillStyle = "#4aa8ff"; c.fillRect(120, 512, 200 * (1 - 0.6 * e), 24); c.fillStyle = "#ffc41a"; c.fillRect(120, 548, 200 * (0.4 + 0.6 * e), 24); txt(c, "IMAGE", 450, 531, "#4aa8ff", 20); txt(c, "COMPORTEMENT", 450, 567, "#ffc41a", 20); R1(c); }
        upd(p);
      }
"""
chips=[NAME("name",0.4,8.0,"« JE NE SUIS PAS UN ROBOT »",'#4aa8ff'),S("c1",1.0,3.2,"TU CLIQUES, ÇA PASSE",G),S("c2",3.3,5.4,"MAIS UN ROBOT SAIT CLIQUER",R),S("c3",5.5,8.0,"COMMENT SAIT-IL QUE TU ES HUMAIN ?",Y)]
stage('stageA','ca',0,8.24,"CAPTCHA",chips,pan(r"""
        drawHook(pf, t, {});"""),LIB2)
chips=[NAME("name",8.6,20.0,"D'ABORD, LE COMPORTEMENT",'#ffc41a'),S("c1",9.9,14.1,"LE SITE OBSERVE TON GESTE",Y),S("c2",14.2,16.9,"UN HUMAIN HÉSITE ET TREMBLE",G),S("c3",17.0,20.0,"UN PROGRAMME VA DROIT AU BUT",R)]
stage('stageB','cb',8.24,20.26,"LE COMPORTEMENT",chips,pan(r"""
        drawMove(pf, t, {});"""),LIB2)
chips=[NAME("name",20.6,31.5,"ENSUITE, LE CONTEXTE",'#38d27a'),S("c1",21.9,24.4,"DES SIGNAUX AUTOUR DU CLIC",Y),S("c2",24.5,28.4,"NAVIGATEUR, COOKIES, PROVENANCE",BL),S("c3",28.5,31.5,"CHAQUE SIGNAL CHANGE LA CONFIANCE",G)]
stage('stageC','cc',20.26,31.7,"LE CONTEXTE",chips,pan(r"""
        drawCtx(pf, t, {});"""),LIB2)
chips=[NAME("name",32.0,45.3,"PUIS, LE SCORE",'#4aa8ff'),S("c1",33.1,37.0,"TOUT EST COMBINÉ EN UNE NOTE",Y),S("c2",37.1,39.1,"BONNE NOTE : TU PASSES",G),S("c3",39.2,45.3,"DOUTE : UN TEST EN PLUS",R)]
stage('stageD','cd',31.7,45.48,"LE SCORE",chips,pan(r"""
        drawScore(pf, t, {});"""),LIB2)
chips=[NAME("name",45.8,56.8,"ENFIN, LA COURSE",'#ff5a5a'),S("c1",46.8,49.5,"TESTS FACILES POUR UN HUMAIN",G),S("c2",49.6,53.3,"MAIS LES PROGRAMMES PROGRESSENT",R),S("c3",53.4,56.8,"ON OBSERVE LE COMPORTEMENT",Y)]
stage('stageE','ce',45.48,57.02,"LA COURSE",chips,pan(r"""
        drawRace(pf, t, {});"""),LIB2)
chips=[S("s1",58.4,63.25,"UN COMPORTEMENT OBSERVÉ",BL,290),S("s2",59.8,63.25,"DES SIGNAUX COMBINÉS EN UN SCORE",Y,370),S("s3",61.1,63.25,"UN TEST SEULEMENT EN CAS DE DOUTE",G,450)]
body=LIGHT+BASE+LIB2+r"""
      var pf = mkCP(5.2, 4.24, PW, PH); pf.m.position.set(0, 0.25, 0); scene.add(pf.m);
      function renderAt(t) {
        if (t < T0 - 0.05 || t > T1 + 0.05) return;
        cam(t, 0, 0, 15.5, 0);
        drawHook(pf, 0, {});
        renderer.render(scene, camera);
      }
"""
final_stage(v,'stageF','cf',57.02,68.67,("LE RÉSUMÉ",63.27),("ET TOI ?",63.42),chips,61.2,63.27,(63.42,"Tu as déjà raté un<br>CAPTCHA plusieurs fois<br>de suite ?"),64.15,64.35,66.13,66.89,body)
st=[('stageA',0,8.24),('stageB',8.24,20.26),('stageC',20.26,31.7),('stageD',31.7,45.48),('stageE',45.48,57.02),('stageF',57.02,68.67)]
make_index('captcha',st,68.67,[],[2.6,5.5,14.2,16.9,24.5,28.6,33.2,39.4,42.2,46.9,49.7,53.6,58.4,63.7])
print('ok')
