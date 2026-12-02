import sys
sys.path.insert(0,'/tmp/claude-0/gen')
from lib_common import *
v=V('foudre',('assets/beads.js','assets/abs.js','assets/cab.js','assets/wd.js'))
stage=mkstage(v)
LIB2=r"""
      var PW = 760, PH = 620;
      var BOLT = [[380,235],[352,285],[398,325],[348,375],[392,415],[360,470],[382,540]];
      function txt(c, s, x, y, col, size, al) { c.fillStyle = col; c.font = "700 " + (size || 30) + "px monospace"; c.textAlign = al || "left"; c.fillText(s, x, y); c.textAlign = "left"; }
      function base(c) { c.clearRect(0, 0, PW, PH); c.fillStyle = "#0a1224"; rr(c, 4, 4, PW - 8, PH - 8, 30); c.fill(); c.strokeStyle = "#2c4577"; c.lineWidth = 5; c.stroke(); }
      function cloud(c, x, y, s, col) { c.fillStyle = col; [[0, 0, 70], [90, -25, 85], [190, -10, 75], [270, 8, 60], [60, 30, 70], [160, 35, 75], [240, 38, 55]].forEach(function (b) { c.beginPath(); c.arc(x + b[0] * s, y + b[1] * s, b[2] * s, 0, 6.3); c.fill(); }); }
      function charge(c, x, y, plus, a) { c.globalAlpha = a; c.fillStyle = plus ? "#ff6a4d" : "#4aa8ff"; c.beginPath(); c.arc(x, y, 17, 0, 6.3); c.fill(); c.strokeStyle = "#fff"; c.lineWidth = 5; c.beginPath(); c.moveTo(x - 9, y); c.lineTo(x + 9, y); if (plus) { c.moveTo(x, y - 9); c.lineTo(x, y + 9); } c.stroke(); c.globalAlpha = 1; }
      function bolt(c, prog, a, w) { if (prog <= 0) return; var n = (BOLT.length - 1) * prog, k = Math.floor(n); c.globalAlpha = a; c.lineJoin = "round"; for (var pass = 0; pass < 2; pass++) { c.strokeStyle = pass ? "#ffffff" : "rgba(255,230,120,0.55)"; c.lineWidth = pass ? w : w * 3.2; c.beginPath(); c.moveTo(BOLT[0][0], BOLT[0][1]); for (var i = 1; i <= k && i < BOLT.length; i++) c.lineTo(BOLT[i][0], BOLT[i][1]); if (k < BOLT.length - 1) { var f = n - k; c.lineTo(BOLT[k][0] + (BOLT[k + 1][0] - BOLT[k][0]) * f, BOLT[k][1] + (BOLT[k + 1][1] - BOLT[k][1]) * f); } c.stroke(); } c.globalAlpha = 1; }
      function drawSky(p, t, o) {
        var c = p.c; base(c);
        if (o.flash > 0) { c.fillStyle = "rgba(255,240,180," + (0.28 * o.flash) + ")"; rr(c, 4, 4, PW - 8, PH - 8, 30); c.fill(); }
        cloud(c, 150, 130, 1.1, o.dark ? "#3b4666" : "#56628a");
        c.fillStyle = "#26324f"; c.fillRect(30, 545, 700, 45);
        if (o.sep > 0) { for (var i = 0; i < 5; i++) { charge(c, 190 + i * 70, 85 + (i % 2) * 30, true, o.sep); charge(c, 190 + i * 70, 205 + (i % 2) * 20, false, o.sep); } }
        if (o.accum > 0) { for (var i = 0; i < 8; i++) { var a = o.accum * Math.min(1, Math.max(0, (o.accum * 8 - i))); charge(c, 170 + (i * 83) % 460, 95 + ((i * 37) % 120), i % 2 === 0, a); } }
        if (o.ground > 0) { for (var i = 0; i < 6; i++) charge(c, 100 + i * 110, 530, true, o.ground); }
        if (o.volt > 0) { c.fillStyle = "#1c2a4a"; rr(c, 660, 150, 50, 360, 14); c.fill(); c.fillStyle = o.volt > 0.95 ? "#ff5a5a" : "#ffc41a"; rr(c, 660, 510 - 360 * o.volt, 50, 360 * o.volt, 14); c.fill(); txt(c, "V", 685, 135, "#c7d3f0", 30, "center"); }
        if (o.air > 0) { c.globalAlpha = o.air; txt(c, "AIR : ISOLANT", 380, 400, "#9fb4e0", 30, "center"); c.strokeStyle = "#9fb4e0"; c.lineWidth = 3; c.setLineDash([10, 10]); c.strokeRect(150, 270, 460, 250); c.setLineDash([]); c.globalAlpha = 1; }
        if (o.spark > 0) { c.strokeStyle = "rgba(255,255,255," + o.spark + ")"; c.lineWidth = 6; c.beginPath(); c.moveTo(450, 545); c.lineTo(440, 545 - 120 * o.spark); c.lineTo(455, 545 - 170 * o.spark); c.stroke(); }
        if (o.heat > 0) { c.globalAlpha = 0.5 * o.heat; c.fillStyle = "#ff8a2a"; rr(c, 340, 235, 80, 300, 40); c.fill(); c.globalAlpha = 1; }
        if (o.ring > 0) { for (var k = 0; k < 3; k++) { var u = (o.ring * 1.4 + k / 3) % 1; c.strokeStyle = "rgba(255,200,120," + (0.8 * (1 - u)) + ")"; c.lineWidth = 6; c.beginPath(); c.ellipse(380, 390, 40 + u * 280, 40 + u * 170, 0, 0, 6.3); c.stroke(); } }
        bolt(c, o.bolt || 0, o.boltA === undefined ? 1 : o.boltA, o.bw || 8);
        if (o.q > 0) { c.globalAlpha = o.q; txt(c, "?", 380, 470, "#ffc41a", 150, "center"); c.globalAlpha = 1; }
        if (o.label && o.label[1] > 0) { c.globalAlpha = o.label[1]; txt(c, o.label[0], 380, 80, "#ffc41a", 40, "center"); c.globalAlpha = 1; }
        upd(p);
      }
      function drawInside(p, t, o) {
        var c = p.c; base(c); cloud(c, 140, 160, 1.15, "#3b4666"); c.globalCompositeOperation = "source-over";
        for (var i = 0; i < 18; i++) { var typ = i % 3, ph = i * 1.7, x = 130 + (i * 71) % 500 + 40 * Math.sin(t * 3 + ph), y = 130 + ((i * 53) % 330) + 45 * Math.sin(t * 4 + ph * 1.3) * o.turb;
          if (typ === 0) { c.fillStyle = "#ffffff"; c.beginPath(); c.moveTo(x, y - 16); c.lineTo(x + 12, y); c.lineTo(x, y + 16); c.lineTo(x - 12, y); c.closePath(); c.fill(); } else if (typ === 1) { c.fillStyle = "#bfe0ff"; c.beginPath(); c.arc(x, y, 12, 0, 6.3); c.fill(); } else { c.fillStyle = "#4aa8ff"; c.beginPath(); c.arc(x, y, 7, 0, 6.3); c.fill(); }
          if (o.chg > 0) charge(c, x + 14, y - 14, y < 300, o.chg); }
        if (o.arrows > 0) { c.globalAlpha = o.arrows; c.strokeStyle = "#38d27a"; c.lineWidth = 10; for (var k = 0; k < 3; k++) { var xx = 190 + k * 190, yy = 480 - ((t * 120 + k * 60) % 140); c.beginPath(); c.moveTo(xx, 520); c.lineTo(xx, 520 - 130); c.stroke(); c.beginPath(); c.moveTo(xx - 22, 405); c.lineTo(xx, 380); c.lineTo(xx + 22, 405); c.stroke(); } c.globalAlpha = 1; }
        if (o.labels) o.labels.forEach(function (l) { if (l[3] > 0) { c.globalAlpha = l[3]; txt(c, l[0], l[1], l[2], "#e4e8f2", 30, "center"); c.globalAlpha = 1; } });
        upd(p);
      }
      function pop(m, a) { m.visible = a > 0.01; m.scale.setScalar(Math.max(0.01, a)); }
"""
NAME=lambda n,a,b,t,col:(n,a,b,t,'neon',290,col)
S=lambda n,a,b,t,col,top=370:(n,a,b,t,'s',top,col)
def pan(drawcall, fn='drawSky'):
    return r"""
      var pf = mkCP(5.2, 4.24, PW, PH); pf.m.position.set(0, 0.0, 0); scene.add(pf.m);
      function renderAt(t) {
        if (t < T0 - 0.05 || t > T1 + 0.05) return;
        cam(t, 0, 0, 15.5, 0);
"""+drawcall+r"""
        renderer.render(scene, camera);
      }
"""
# A
chips=[NAME("name",0.4,10.6,"COMMENT NAÎT LA FOUDRE",'#4aa8ff'),S("c1",1.0,4.9,"UN ÉCLAIR, PUIS LE TONNERRE",Y),S("c2",5.2,7.6,"D'OÙ VIENT CETTE ÉNERGIE ?",R),S("c3",7.7,10.6,"DES CHARGES QUI S'ACCUMULENT",G)]
stage('stageA','fa',0,10.7,"L'ORAGE",chips,pan(r"""
        var fl = Math.max(0, 1 - Math.abs(t - 2.0) / 0.35) + Math.max(0, 1 - Math.abs(t - 2.6) / 0.15) * 0.6;
        drawSky(pf, t, { dark: true, flash: fl, bolt: ease(seg(t, 1.72, 1.95)), boltA: t > 2.9 ? 0 : 1, bw: 9, q: ease(seg(t, 5.6, 6.1)) * (1 - ease(seg(t, 7.6, 8.0))), accum: ease(seg(t, 8.2, 10.0)) });"""),LIB2)
# B
chips=[NAME("name",11.1,21.3,"D'ABORD, LE NUAGE",'#ffc41a'),S("c1",12.5,16.0,"GLACE, GRÉSIL, GOUTTELETTES",Y),S("c2",16.1,18.2,"DES COURANTS D'AIR VIOLENTS",BL),S("c3",18.3,21.3,"ELLES S'ENTRECHOQUENT ET SE CHARGENT",G)]
stage('stageB','fb',10.7,21.4,"LE NUAGE",chips,pan(r"""
        drawInside(pf, t, { turb: 0.4 + 0.6 * ease(seg(t, 16.2, 17.2)), arrows: ease(seg(t, 16.6, 17.2)) * (1 - ease(seg(t, 19.2, 19.8))), chg: ease(seg(t, 19.6, 20.3)), labels: [["GLACE", 180, 500, ease(seg(t, 13.4, 13.9))], ["GRÉSIL", 380, 500, ease(seg(t, 14.4, 14.9))], ["GOUTTES", 580, 500, ease(seg(t, 15.4, 15.9))]] });""","drawInside"),LIB2)
# C
chips=[NAME("name",22.0,31.8,"LA SÉPARATION",'#4aa8ff'),S("c1",23.5,26.0,"CHARGES + EN HAUT",R),S("c2",26.2,28.5,"CHARGES − EN BAS",BL),S("c3",28.6,31.8,"LE SOL SE CHARGE POSITIVEMENT",Y)]
stage('stageC','fc',21.4,31.9,"LES CHARGES",chips,pan(r"""
        drawSky(pf, t, { dark: true, sep: ease(seg(t, 24.0, 26.6)), ground: ease(seg(t, 30.0, 31.0)) });"""),LIB2)
# D
chips=[NAME("name",32.3,40.2,"LA TENSION MONTE",'#ffc41a'),S("c1",33.6,37.0,"L'AIR : TRÈS MAUVAIS CONDUCTEUR",R),S("c2",37.1,38.9,"UNE DIFFÉRENCE ÉNORME",Y),S("c3",39.0,40.2,"LE COURANT PASSE",G)]
stage('stageD','fd',31.9,40.3,"LA TENSION",chips,pan(r"""
        drawSky(pf, t, { dark: true, sep: 1, ground: 1, volt: ease(seg(t, 32.6, 38.2)), air: ease(seg(t, 34.0, 34.6)) * (1 - ease(seg(t, 38.6, 39.2))) });"""),LIB2)
# E
chips=[NAME("name",40.7,47.8,"LE CANAL",'#38d27a'),S("c1",41.2,44.4,"UN CANAL S'OUVRE, PAR À-COUPS",Y),S("c2",45.1,47.2,"RENCONTRE UNE ÉTINCELLE MONTANTE",BL)]
stage('stageE','fe',40.3,47.9,"LE CANAL",chips,pan(r"""
        var pr = Math.floor(seg(t, 40.7, 44.4) * 6) / 6;
        drawSky(pf, t, { dark: true, sep: 1, ground: 1, bolt: pr, boltA: 0.6, bw: 4, spark: ease(seg(t, 45.4, 46.8)), label: t > 47.1 ? ["CIRCUIT COMPLET", ease(seg(t, 47.1, 47.5))] : null });"""),LIB2)
# F
chips=[NAME("name",48.3,52.9,"L'ÉCLAIR",'#ffc41a'),S("c1",49.1,52.9,"UN COURANT ÉNORME CIRCULE",Y)]
stage('stageF','ff',47.9,53.0,"L'ÉCLAIR",chips,pan(r"""
        var fl = Math.max(0, 1 - Math.abs(t - 51.6) / 0.6);
        drawSky(pf, t, { dark: true, flash: fl, bolt: 1, boltA: 0.5 + 0.5 * (t > 49.0 ? 1 : 0), bw: 6 + 8 * ease(seg(t, 49.0, 50.5)) });"""),LIB2)
# G
chips=[NAME("name",53.3,60.3,"LE TONNERRE",'#ff8a2a'),S("c1",54.6,56.4,"LE COURANT CHAUFFE L'AIR",R),S("c2",56.5,58.5,"IL SE DILATE D'UN COUP",Y),S("c3",58.6,60.3,"ÇA FAIT UN BRUIT",G)]
stage('stageG','fg',53.0,60.5,"LE TONNERRE",chips,pan(r"""
        drawSky(pf, t, { dark: true, sep: 1, ground: 1, bolt: 1, boltA: 0.35, bw: 5, heat: ease(seg(t, 54.8, 56.0)), ring: t > 56.9 ? (t - 56.9) * 0.5 : 0 });"""),LIB2)
# H
chips=[S("s1",61.2,66.5,"DES CHARGES QUI SE SÉPARENT",BL,290),S("s2",62.7,66.5,"UN AIR QUI CÈDE",Y,370),S("s3",64.0,66.5,"UN CANAL QUI S'ILLUMINE",G,450)]
body=LIGHT+BASE+LIB2+r"""
      var pf = mkCP(5.2, 4.24, PW, PH); pf.m.position.set(0, 0.2, 0); scene.add(pf.m);
      function renderAt(t) {
        if (t < T0 - 0.05 || t > T1 + 0.05) return;
        cam(t, 0, 0, 15.5, 0);
        var f = (t * 0.5) % 1;
        drawSky(pf, t, { dark: true, sep: 1, ground: 1, bolt: 1, boltA: 0.4 + 0.6 * (Math.sin(t * 3) > 0.6 ? 1 : 0), bw: 6 });
        renderer.render(scene, camera);
      }
"""
final_stage(v,'stageH','fh',60.5,72.33,("LE RÉSUMÉ",66.6),("ET TOI ?",66.7),chips,65.2,66.6,(66.6,"Tu comptes les secondes<br>entre l'éclair et<br>le tonnerre ?"),67.4,67.6,69.4,70.1,body)
st=[('stageA',0,10.7),('stageB',10.7,21.4),('stageC',21.4,31.9),('stageD',31.9,40.3),('stageE',40.3,47.9),('stageF',47.9,53.0),('stageG',53.0,60.5),('stageH',60.5,72.33)]
make_index('foudre',st,72.33,[],[1.8,4.0,8.5,13.0,17.0,20.0,25.0,28.0,34.0,38.4,41.5,44.0,46.5,49.1,53.9,57.0,61.5,66.7])
print('ok')
