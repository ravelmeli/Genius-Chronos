import sys
sys.path.insert(0,'/tmp/claude-0/gen')
from libpan import *
v=V('elnino',('assets/beads.js','assets/abs.js','assets/cab.js','assets/wd.js'))
stage=mkstage(v)
LIB2=JSC+r"""
      function cloudS(c, x, y, s, col) { c.fillStyle = col; [[0, 0, 22], [24, -10, 28], [54, -4, 24], [74, 6, 18], [18, 12, 20], [48, 14, 22]].forEach(function (b) { c.beginPath(); c.arc(x + b[0] * s, y + b[1] * s, b[2] * s, 0, 6.3); c.fill(); }); }
      function drawPac(p, t, o) {
        var c = p.c; base(c);
        c.fillStyle = "#0e2a4d"; c.fillRect(20, 20, 720, 580);
        c.fillStyle = "#3a4a2e"; c.beginPath(); c.moveTo(20, 20); c.lineTo(110, 20); c.lineTo(80, 150); c.lineTo(100, 300); c.lineTo(20, 340); c.closePath(); c.fill();
        c.beginPath(); c.moveTo(740, 20); c.lineTo(640, 20); c.lineTo(620, 110); c.lineTo(690, 190); c.lineTo(670, 330); c.lineTo(700, 420); c.lineTo(660, 600); c.lineTo(740, 600); c.closePath(); c.fill();
        txt(c, "ASIE", 60, 90, "#9fb08c", 22, "center"); txt(c, "AMÉRIQUES", 690, 520, "#9fb08c", 20, "center");
        c.strokeStyle = "#35527c"; c.lineWidth = 3; c.setLineDash([12, 10]); c.beginPath(); c.moveTo(110, 360); c.lineTo(660, 360); c.stroke(); c.setLineDash([]);
        if (o.warm > 0) { var w = o.warm; var g = c.createLinearGradient(130, 0, 640, 0); g.addColorStop(0, "rgba(255,90,60,0)"); g.addColorStop(0.3, "rgba(255,90,60,0.85)"); g.addColorStop(1, "rgba(255,170,60,0.85)"); A(c, w); c.fillStyle = g; c.beginPath(); c.ellipse(390, 360, 270 * (0.3 + 0.7 * w), 60, 0, 0, 6.3); c.fill(); R1(c); }
        if (o.wind > 0) { var s = o.wind; A(c, 0.9); for (var k = 0; k < 3; k++) { var y = 440 + k * 45, L = 40 + 200 * s; arrow(c, 560, y, 560 - L, y, "#9fd0ff", 6 + 4 * s); } R1(c); }
        if (o.up > 0) { A(c, o.up); for (var k = 0; k < 4; k++) { var x = 250 + k * 90, yy = 330 - ((t * 60 + k * 30) % 110); c.strokeStyle = "#ff9a7a"; c.lineWidth = 6; c.beginPath(); c.moveTo(x, 330); c.lineTo(x, 250); c.stroke(); c.beginPath(); c.moveTo(x - 14, 268); c.lineTo(x, 245); c.lineTo(x + 14, 268); c.stroke(); } cloudS(c, 230, 180, 1.6, "#9aa7c8"); cloudS(c, 370, 150, 1.8, "#9aa7c8"); cloudS(c, 480, 195, 1.4, "#9aa7c8"); R1(c); }
        if (o.rain > 0) { A(c, o.rain); c.strokeStyle = "#4aa8ff"; c.lineWidth = 4; for (var i = 0; i < 14; i++) { var rx = 220 + (i * 41) % 300, ry = 220 + ((t * 120 + i * 37) % 90); c.beginPath(); c.moveTo(rx, ry); c.lineTo(rx - 6, ry + 20); c.stroke(); } R1(c); }
        var jy = 200 + 90 * (o.jet || 0);
        if (o.jetOn > 0) { A(c, o.jetOn); c.strokeStyle = "#e4e8f2"; c.lineWidth = 8; c.beginPath(); c.moveTo(130, 220); c.bezierCurveTo(260, 170, 350, jy + 40, 470, jy); c.bezierCurveTo(560, jy - 20, 620, jy + 10, 660, jy + 30); c.stroke(); txt(c, "COURANT-JET", 380, jy - 28, "#e4e8f2", 24, "center"); R1(c); }
        if (o.flor > 0) { A(c, o.flor); c.fillStyle = "#ffc41a"; c.beginPath(); c.arc(650, 250, 14 + 3 * Math.sin(t * 5), 0, 6.3); c.fill(); txt(c, "FLORIDE", 540, 256, "#ffc41a", 26, "center"); if (o.flRain > 0) { c.strokeStyle = "#4aa8ff"; c.lineWidth = 4; for (var i = 0; i < 6; i++) { var rx = 636 + i * 6, ry = 268 + ((t * 100 + i * 20) % 40); c.beginPath(); c.moveTo(rx, ry); c.lineTo(rx - 4, ry + 14); c.stroke(); } } R1(c); }
        if (o.q > 0) { A(c, o.q); txt(c, "?", 380, 320, "#ffc41a", 150, "center"); R1(c); }
        if (o.lbl && o.lbl[1] > 0) { A(c, o.lbl[1]); txt(c, o.lbl[0], 380, o.lbl[2] || 580, "#ffc41a", 30, "center"); R1(c); }
        if (o.heat > 0) { A(c, o.heat); arrow(c, 460, 330, 600, 330, "#ff8a2a", 12); R1(c); }
        upd(p);
      }
"""
chips=[NAME("name",0.3,9.7,"COMMENT EL NIÑO CHANGE LA MÉTEO",'#4aa8ff'),S("c1",0.9,3.4,"PLUS DE PLUIE EN FLORIDE",Y),S("c2",3.5,5.2,"À CAUSE D'EL NIÑO",R),S("c3",5.3,9.7,"UN OCÉAN CHANGE LA MÉTEO AILLEURS ?",BL)]
stage('stageA','ea',0,9.8,"LA MÉTÉO",chips,pan(r"""
        drawPac(pf, t, { flor: ease(seg(t, 1.2, 1.8)), flRain: ease(seg(t, 1.8, 2.4)), q: ease(seg(t, 6.0, 6.5)) * (1 - ease(seg(t, 8.0, 8.4))), warm: ease(seg(t, 3.8, 4.8)) * 0.8, lbl: ["AUTRE BOUT DU MONDE", ease(seg(t, 7.8, 8.4)) * (1 - ease(seg(t, 9.4, 9.7)))] });"""),LIB2)
chips=[NAME("name",10.3,16.1,"D'ABORD, L'OCÉAN",'#4aa8ff'),S("c1",11.8,14.5,"EAU DU PACIFIQUE PLUS CHAUDE",Y),S("c2",14.6,16.1,"QUE D'HABITUDE",R)]
stage('stageB','eb',9.8,16.2,"L'OCÉAN",chips,pan(r"""
        drawPac(pf, t, { warm: ease(seg(t, 12.6, 15.2)), lbl: ["EAU PLUS CHAUDE", ease(seg(t, 13.5, 14.0))] });"""),LIB2)
chips=[NAME("name",16.8,23.3,"L'AIR",'#ffc41a'),S("c1",18.0,20.3,"L'EAU CHAUDE RÉCHAUFFE L'AIR",Y),S("c2",20.4,23.3,"L'AIR MONTE : NUAGES ET PLUIE",G)]
stage('stageC','ec',16.2,23.4,"L'AIR",chips,pan(r"""
        drawPac(pf, t, { warm: 1, up: ease(seg(t, 19.5, 20.5)), rain: ease(seg(t, 21.8, 22.4)) });"""),LIB2)
chips=[NAME("name",23.8,28.5,"LES VENTS",'#4aa8ff'),S("c1",24.7,26.8,"LES VENTS FAIBLISSENT",Y),S("c2",26.9,28.5,"LA CHALEUR SE DÉPLACE",R)]
stage('stageD','ed',23.4,28.6,"LES VENTS",chips,pan(r"""
        drawPac(pf, t, { warm: 1, wind: 1 - 0.8 * ease(seg(t, 25.8, 27.2)), heat: ease(seg(t, 27.2, 27.8)), up: 0.5 });"""),LIB2)
chips=[NAME("name",29.0,38.0,"LE DÉCALAGE",'#38d27a'),S("c1",30.8,34.8,"LES COURANTS D'AIR SE DÉCALENT",Y),S("c2",34.9,38.0,"JUSQU'EN AMÉRIQUE DU NORD",G)]
stage('stageE','ee',28.6,38.1,"LE DÉCALAGE",chips,pan(r"""
        drawPac(pf, t, { warm: 0.8, jetOn: ease(seg(t, 30.9, 31.4)), jet: ease(seg(t, 32.2, 34.2)), flor: ease(seg(t, 34.6, 35.2)), flRain: ease(seg(t, 35.2, 35.8)), rain: 0 });"""),LIB2)
chips=[S("s1",38.8,43.1,"UNE EAU PLUS CHAUDE",BL,290),S("s2",40.0,43.1,"DE L'AIR QUI MONTE",Y,370),S("s3",41.2,43.1,"DES VENTS QUI CHANGENT",G,450)]
body=LIGHT+BASE+LIB2+r"""
      var pf = mkCP(5.2, 4.24, PW, PH); pf.m.position.set(0, 0.25, 0); scene.add(pf.m);
      function renderAt(t) {
        if (t < T0 - 0.05 || t > T1 + 0.05) return;
        cam(t, 0, 0, 15.5, 0);
        drawPac(pf, t, { warm: 1, up: 1, rain: 1, wind: 0.3, jetOn: 1, jet: 1, flor: 1, flRain: 1 });
        renderer.render(scene, camera);
      }
"""
final_stage(v,'stageF','ef',38.1,48.81,("LE RÉSUMÉ",43.2),("ET TOI ?",43.34),chips,41.9,43.2,(43.2,"Tu as déjà ressenti<br>un hiver étrange ?"),44.0,44.2,45.6,46.5,body)
st=[('stageA',0,9.8),('stageB',9.8,16.2),('stageC',16.2,23.4),('stageD',23.4,28.6),('stageE',28.6,38.1),('stageF',38.1,48.81)]
make_index('elnino',st,48.81,[],[2.0,6.2,9.0,13.0,15.0,19.8,22.0,26.0,27.5,31.5,34.5,36.0,40.0,44.0])
print('ok')
