import sys
sys.path.insert(0,'/tmp/claude-0/gen')
from libpan import *
from lib3 import L3
v=V('euromillions',('assets/beads.js','assets/abs.js','assets/cab.js','assets/wd.js'))
stage=mkstage(v)
LIB2=JSC+L3+r"""
      function ball(c, x, y, r, col, n) { dot(c, x, y, r, col); if (n !== undefined) txt(c, "" + n, x, y + r * 0.35, "#0b1426", r * 0.9, "center"); }
      function drawHook(p, t, o) {
        var c = p.c; base(c); c.fillStyle = "#e4e8f2"; rr(c, 150, 90, 460, 300, 20); c.fill(); txt(c, "EUROMILLIONS", 380, 150, "#0b1426", 36, "center");
        for (var i = 0; i < 5; i++) ball(c, 220 + i * 80, 230, 28, "#ffc41a", [7, 14, 23, 31, 44][i]); ball(c, 300, 320, 24, "#4aa8ff"); ball(c, 380, 320, 24, "#4aa8ff");
        var j = ease(seg(t, 1.0, 3.8)); A(c, ease(seg(t, 0.8, 1.4))); txt(c, "PLUS DE " + Math.round(157 * j) + " MILLIONS €", 380, 480, "#38d27a", 44, "center"); R1(c);
        var q = ease(seg(t, 5.0, 5.6)); if (q > 0) { A(c, q); txt(c, "?", 380, 590, "#ffc41a", 80, "center"); R1(c); }
        upd(p);
      }
      function drawRule(p, t, o) {
        var c = p.c; base(c);
        for (var i = 0; i < 50; i++) { var x = 70 + (i % 10) * 66, y = 70 + Math.floor(i / 10) * 62, hit = [3, 11, 19, 33, 46].indexOf(i) >= 0 && t > 9.4 + [3, 11, 19, 33, 46].indexOf(i) * 0.4; ball(c, x, y, 22, hit ? "#ffc41a" : "#1d2a4d", i + 1); }
        var s = ease(seg(t, 9.0, 9.8)); A(c, s); txt(c, "5 NUMÉROS PARMI 50", 380, 410, "#ffc41a", 28, "center"); R1(c);
        var e = ease(seg(t, 11.7, 12.5)); if (e > 0) { A(c, e); for (var i = 0; i < 12; i++) ball(c, 90 + i * 54, 500, 20, (i === 3 || i === 8) && t > 12.2 ? "#4aa8ff" : "#1d2a4d", i + 1); txt(c, "2 ÉTOILES PARMI 12", 380, 580, "#4aa8ff", 28, "center"); R1(c); }
        upd(p);
      }
      function drawComb(p, t, o) {
        var c = p.c; base(c);
        var a = ease(seg(t, 15.0, 15.8)); A(c, a); txt(c, "5 PARMI 50", 80, 90, "#c7d3f0", 26); txt(c, "PLUS DE 2 MILLIONS", 80, 150, "#ffc41a", 44); R1(c);
        var b = ease(seg(t, 19.6, 20.4)); if (b > 0) { A(c, b); txt(c, "×  66  (2 PARMI 12)", 80, 230, "#4aa8ff", 40); R1(c); }
        var d = ease(seg(t, 22.6, 23.4)); if (d > 0) { A(c, d); c.fillStyle = "#e4e8f2"; c.fillRect(80, 262, 600, 4); txt(c, "= PLUS DE 139 MILLIONS", 80, 330, "#38d27a", 38); R1(c); }
        var g = ease(seg(t, 25.1, 25.9)); if (g > 0) { A(c, g); for (var i = 0; i < 400; i++) dot(c, 70 + (i % 40) * 16, 370 + Math.floor(i / 40) * 16, 5, i === 237 ? "#ff4d4d" : "#2c4a85"); txt(c, "1 CHANCE SUR 139 MILLIONS", 380, 600, "#ff5a5a", 30, "center"); R1(c); }
        upd(p);
      }
      function drawRand(p, t, o) {
        var c = p.c; base(c);
        var m = ease(seg(t, 30.0, 30.8)) * (1 - ease(seg(t, 33.2, 33.6))); if (m > 0) { A(c, m); c.strokeStyle = "#8fb8ff"; c.lineWidth = 8; c.beginPath(); c.arc(380, 270, 190, 0, 6.3); c.stroke(); for (var i = 0; i < 9; i++) { var an = t * (1.2 + i * 0.13) + i * 0.7; ball(c, 380 + 120 * Math.cos(an) * Math.sin(i + 1), 270 + 110 * Math.sin(an * 1.1), 22, ["#e8503a", "#4aa8ff", "#ffc41a", "#38d27a", "#b26bff", "#ff7ac8"][i % 6], 1 + i * 5); } txt(c, "PAS DE MÉMOIRE", 380, 540, "#c7d3f0", 30, "center"); R1(c); }
        var n = ease(seg(t, 33.6, 34.4)) * (1 - ease(seg(t, 38.6, 39.0))); if (n > 0) { A(c, n); ball(c, 380, 220, 70, "#ffc41a", 17); txt(c, "PAS SORTI DEPUIS LONGTEMPS", 380, 350, "#c7d3f0", 24, "center"); var r = ease(seg(t, 36.0, 36.8)); if (r > 0) { txt(c, "« EN RETARD » ?", 380, 420, "#ff5a5a", 36, "center"); c.strokeStyle = "#ff4d4d"; c.lineWidth = 8; c.beginPath(); c.moveTo(190, 412); c.lineTo(190 + 380 * r, 412); c.stroke(); } var s = ease(seg(t, 37.2, 38.0)); if (s > 0) txt(c, "MÊME CHANCE QU'AVANT", 380, 520, "#38d27a", 32, "center"); R1(c); }
        var w = ease(seg(t, 39.0, 39.8)); if (w > 0) { A(c, w); for (var i = 0; i < 5; i++) ball(c, 170 + i * 105, 180, 36, "#ffc41a", i + 1); var o2 = [9, 23, 31, 38, 47]; for (var i = 0; i < 5; i++) ball(c, 170 + i * 105, 340, 36, "#4aa8ff", o2[i]); txt(c, "=", 380, 275, "#fff", 50, "center"); txt(c, "MÊME PROBABILITÉ", 380, 500, "#38d27a", 34, "center"); R1(c); }
        upd(p);
      }
      function drawShare(p, t, o) {
        var c = p.c; base(c);
        for (var i = 0; i < 50; i++) { var x = 70 + (i % 10) * 66, y = 60 + Math.floor(i / 10) * 56, inb = i < 31, k = ease(seg(t, 45.6, 46.4)); ball(c, x, y, 20, inb && k > 0 ? "#ff7ac8" : "#1d2a4d", i + 1); }
        var a = ease(seg(t, 46.4, 47.2)) * (1 - ease(seg(t, 50.0, 50.5))); if (a > 0) { A(c, a); txt(c, "DATES DE NAISSANCE : 1 À 31", 380, 380, "#ff7ac8", 28, "center"); R1(c); }
        var b = ease(seg(t, 50.2, 51.0)) * (1 - ease(seg(t, 53.4, 53.8))); if (b > 0) { A(c, b); dot(c, 380, 470, 40, "#ffc41a"); txt(c, "€", 380, 485, "#0b1426", 44, "center"); var sp = ease(seg(t, 51.0, 52.0)) * (1 - ease(seg(t, 53.4, 53.8))); for (var i = 0; i < 3; i++) { A(c, sp); person(c, 140 + i * 240, 560, 0.7, "#9fb8e8"); arrow(c, 380, 495, 140 + i * 240, 525, "#ffc41a", 5); R1(c); } txt(c, "JACKPOT PARTAGÉ", 380, 410, "#ffc41a", 28, "center"); R1(c); }
        var g = ease(seg(t, 53.8, 54.6)); if (g > 0) { A(c, g); c.fillStyle = "#0e1c36"; c.fillRect(40, 360, 680, 250); txt(c, "MÊME CHANCE", 380, 470, "#38d27a", 40, "center"); txt(c, "MAIS LE GAIN PEUT CHANGER", 380, 540, "#c7d3f0", 28, "center"); R1(c); }
        upd(p);
      }
      function drawLimit(p, t, o) {
        var c = p.c; base(c);
        var a = ease(seg(t, 61.0, 61.8)); A(c, a); c.fillStyle = "#e4e8f2"; rr(c, 210, 90, 340, 180, 16); c.fill(); txt(c, "UN TICKET", 380, 190, "#0b1426", 34, "center"); R1(c);
        var b = ease(seg(t, 61.8, 62.6)); if (b > 0) { A(c, b); dot(c, 380, 340, 3, "#ff4d4d"); txt(c, "UNE CHANCE MINUSCULE", 380, 400, "#ffc41a", 32, "center"); R1(c); }
        var d = ease(seg(t, 63.0, 63.8)); if (d > 0) { A(c, d); c.fillStyle = "#101c38"; rr(c, 90, 460, 580, 50, 14); c.fill(); c.fillStyle = "#38d27a"; rr(c, 90, 460, 260, 50, 14); c.fill(); txt(c, "CE QUE TU PEUX PERDRE", 380, 570, "#c7d3f0", 28, "center"); R1(c); }
        upd(p);
      }
"""
chips=[NAME("name",0.4,7.6,"COMBIEN DE CHANCES ?",'#ffc41a'),S("c1",0.8,4.5,"PLUS DE 157 MILLIONS D'EUROS",G),S("c2",4.8,7.6,"POURQUOI SI RARE ?",R)]
stage('stageA','ea',0,7.66,"EUROMILLIONS",chips,pan(r"""
        drawHook(pf, t, {});"""),LIB2)
chips=[NAME("name",8.0,13.7,"D'ABORD, LE PRINCIPE",'#ffc41a'),S("c1",9.0,11.6,"5 NUMÉROS PARMI 50",BL),S("c2",11.7,13.7,"2 ÉTOILES PARMI 12",Y)]
stage('stageB','eb',7.66,13.84,"LE PRINCIPE",chips,pan(r"""
        drawRule(pf, t, {});"""),LIB2)
chips=[NAME("name",14.2,28.8,"ENSUITE, LES COMBINAISONS",'#4aa8ff'),S("c1",15.0,19.5,"PLUS DE 2 MILLIONS DE FAÇONS",BL),S("c2",19.6,22.5,"× 66 FAÇONS POUR LES ÉTOILES",Y),S("c3",22.6,25.0,"PLUS DE 139 MILLIONS",G),S("c4",25.1,28.8,"1 CHANCE SUR 139 MILLIONS",R)]
stage('stageC','ec',13.84,28.88,"LES COMBINAISONS",chips,pan(r"""
        drawComb(pf, t, {});"""),LIB2)
chips=[NAME("name",29.2,44.1,"PUIS, LE HASARD",'#38d27a'),S("c1",30.0,31.6,"CHAQUE TIRAGE EST INDÉPENDANT",BL),S("c2",31.7,33.3,"LES BOULES N'ONT PAS DE MÉMOIRE",Y),S("c3",33.4,38.6,"UN NUMÉRO « EN RETARD » N'EXISTE PAS",R),S("c4",38.7,44.1,"1-2-3-4-5 : MÊME PROBABILITÉ",G)]
stage('stageD','ed',28.88,44.18,"LE HASARD",chips,pan(r"""
        drawRand(pf, t, {});"""),LIB2)
chips=[NAME("name",44.5,59.3,"ENFIN, LE PARTAGE",'#ffc41a'),S("c1",45.6,50.0,"DES DATES DE NAISSANCE",BL),S("c2",50.1,53.3,"JACKPOT PLUS SOUVENT PARTAGÉ",Y),S("c3",53.4,59.3,"MÊME CHANCE, GAIN DIFFÉRENT",G)]
stage('stageE','ee',44.18,59.48,"LE PARTAGE",chips,pan(r"""
        drawShare(pf, t, {});"""),LIB2)
chips=[NAME("name",59.8,65.5,"À RETENIR",'#38d27a'),S("c1",60.9,62.8,"UNE CHANCE MINUSCULE",Y),S("c2",62.9,65.5,"NE JOUE QUE CE QUE TU PEUX PERDRE",R)]
stage('stageF','ef',59.48,65.66,"À RETENIR",chips,pan(r"""
        drawLimit(pf, t, {});"""),LIB2)
chips=[S("s1",66.0,71.13,"UNE GRILLE PARMI DES MILLIONS",BL,290),S("s2",67.4,71.13,"UN HASARD SANS MÉMOIRE",Y,370),S("s3",68.7,71.13,"DES NUMÉROS TRÈS PARTAGÉS",G,450)]
body=LIGHT+BASE+LIB2+r"""
      var pf = mkCP(5.2, 4.24, PW, PH); pf.m.position.set(0, 0.25, 0); scene.add(pf.m);
      function renderAt(t) {
        if (t < T0 - 0.05 || t > T1 + 0.05) return;
        cam(t, 0, 0, 15.5, 0);
        drawLimit(pf, 0, {});
        renderer.render(scene, camera);
      }
"""
final_stage(v,'stageG','eg',65.66,75.6,("LE RÉSUMÉ",71.13),("ET TOI ?",71.28),chips,69.2,71.13,(71.28,"Tu joues déjà<br>à l'EuroMillions ?"),72.0,72.2,73.05,73.91,body)
st=[('stageA',0,7.66),('stageB',7.66,13.84),('stageC',13.84,28.88),('stageD',28.88,44.18),('stageE',44.18,59.48),('stageF',59.48,65.66),('stageG',65.66,75.6)]
make_index('euromillions',st,75.6,[],[0.8,4.8,9.0,11.7,15.0,19.6,22.6,25.1,30.0,33.4,38.7,45.6,50.2,53.4,60.9,62.9,66.0,71.4])
print('ok')
