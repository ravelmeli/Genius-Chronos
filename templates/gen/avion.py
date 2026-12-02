import sys
sys.path.insert(0,'/tmp/claude-0/gen')
from lib_common import *
v=V('avion',('assets/beads.js','assets/abs.js','assets/cab.js','assets/wd.js'))
stage=mkstage(v)
LIB2=r"""
      var PW = 760, PH = 620;
      function arrow(c, x1, y1, x2, y2, col, lw) { var a = Math.atan2(y2 - y1, x2 - x1); c.strokeStyle = col; c.fillStyle = col; c.lineWidth = lw || 10; c.beginPath(); c.moveTo(x1, y1); c.lineTo(x2 - 18 * Math.cos(a), y2 - 18 * Math.sin(a)); c.stroke(); c.beginPath(); c.moveTo(x2, y2); c.lineTo(x2 - 34 * Math.cos(a - 0.45), y2 - 34 * Math.sin(a - 0.45)); c.lineTo(x2 - 34 * Math.cos(a + 0.45), y2 - 34 * Math.sin(a + 0.45)); c.closePath(); c.fill(); }
      function txt(c, s, x, y, col, size, al) { c.fillStyle = col; c.font = "700 " + (size || 30) + "px monospace"; c.textAlign = al || "left"; c.fillText(s, x, y); c.textAlign = "left"; }
      function base(c) { c.clearRect(0, 0, PW, PH); c.fillStyle = "#0b1426"; rr(c, 4, 4, PW - 8, PH - 8, 30); c.fill(); c.strokeStyle = "#2c4577"; c.lineWidth = 5; c.stroke(); }
      function wingPath(c) { c.beginPath(); c.moveTo(-170, 6); c.quadraticCurveTo(-175, -30, -60, -44); c.quadraticCurveTo(60, -50, 175, 8); c.quadraticCurveTo(0, 16, -170, 6); c.closePath(); }
      function drawWing(p, t, o) {
        var c = p.c; base(c);
        var CX = 340, CY = 320;
        if (o.pres > 0) { c.globalAlpha = 0.5 * o.pres; var g = c.createLinearGradient(0, 120, 0, 300); g.addColorStop(0, "rgba(60,140,255,0)"); g.addColorStop(1, "rgba(60,140,255,0.8)"); c.fillStyle = g; c.fillRect(140, 120, 400, 180); var g2 = c.createLinearGradient(0, 340, 0, 520); g2.addColorStop(0, "rgba(255,80,60,0.8)"); g2.addColorStop(1, "rgba(255,80,60,0)"); c.fillStyle = g2; c.fillRect(140, 340, 400, 180); c.globalAlpha = 1; }
        if (o.flow > 0) { for (var k = 0; k < 9; k++) { var y0 = 120 + k * 45; if (Math.abs(y0 - CY) < 25) continue; var top = y0 < CY; c.strokeStyle = "rgba(160,205,255," + (0.35 * o.flow) + ")"; c.lineWidth = 3; c.beginPath(); var pts = []; for (var i = 0; i <= 40; i++) { var x = 30 + i * 17.5; var bump = (top ? -1 : 0.35) * 60 * Math.exp(-Math.pow((x - CX) / 120, 2)) * Math.exp(-Math.abs(y0 - CY) / 140); var dn = o.defl * 70 * (1 / (1 + Math.exp(-(x - CX - 120) / 40))) * Math.exp(-Math.abs(y0 - CY) / 220); var y = y0 + bump + dn; pts.push([x, y]); i ? c.lineTo(x, y) : c.moveTo(x, y); } c.stroke(); for (var d = 0; d < 3; d++) { var u = (t * 0.45 + d / 3 + k * 0.11) % 1, idx = Math.floor(u * 40), pp = pts[idx]; c.fillStyle = "rgba(220,240,255," + o.flow + ")"; c.beginPath(); c.arc(pp[0], pp[1], 6, 0, 6.3); c.fill(); } } }
        c.save(); c.translate(CX, CY); c.rotate(0.17); wingPath(c); c.fillStyle = "#c7d3f0"; c.fill(); c.strokeStyle = "#fff"; c.lineWidth = 4; c.stroke(); c.restore();
        if (o.pres > 0) { c.globalAlpha = o.pres; txt(c, "BASSE", CX, 140, "#7fb4ff", 32, "center"); txt(c, "ÉLEVÉE", CX, 520, "#ff8a7a", 32, "center"); c.globalAlpha = 1; }
        if (o.arDown > 0) { c.globalAlpha = o.arDown; arrow(c, 560, 330, 560, 330 + 150 * o.arDown, "#ffc41a", 12); txt(c, "AIR", 590, 430, "#ffc41a", 30); c.globalAlpha = 1; }
        if (o.arUp > 0) { c.globalAlpha = o.arUp; arrow(c, CX, 260, CX, 260 - 100 * o.arUp, "#38d27a", 14); txt(c, "AILE", CX + 40, 195, "#38d27a", 30); c.globalAlpha = 1; }
        if (o.labels) o.labels.forEach(function (l) { if (l[3] > 0) { c.globalAlpha = l[3]; txt(c, l[0], l[1], l[2], "#ffc41a", 30, "center"); c.globalAlpha = 1; } });
        upd(p);
      }
      function drawPlane(p, t, o) {
        var c = p.c; base(c); var X = 380, Y = 300 + (o.bob || 0);
        c.save(); c.translate(X, Y);
        c.fillStyle = "#dfe6f5"; c.beginPath(); c.ellipse(0, 0, 250, 46, 0, 0, 6.3); c.fill();
        c.fillStyle = "#b9c6e6"; c.beginPath(); c.moveTo(-160, -20); c.lineTo(-250, -120); c.lineTo(-200, -120); c.lineTo(-90, -30); c.closePath(); c.fill();
        c.fillStyle = "#8aa0d0"; c.beginPath(); c.moveTo(-20, 10); c.lineTo(80, 80); c.lineTo(20, 84); c.lineTo(-90, 20); c.closePath(); c.fill();
        c.fillStyle = "#4a5a82"; c.beginPath(); c.ellipse(30, 70, 38, 16, 0, 0, 6.3); c.fill();
        c.fillStyle = "#2c4577"; for (var i = 0; i < 7; i++) c.fillRect(70 + i * 22, -20, 14, 14);
        c.restore();
        if (o.down > 0) { arrow(c, X, Y + 50, X, Y + 50 + 150 * o.down, "#ff5a5a", 14); txt(c, "POIDS", X + 24, Y + 50 + 150 * o.down, "#ff5a5a", 30); }
        if (o.up > 0) { arrow(c, X - 10, Y - 40, X - 10, Y - 40 - 150 * o.up, "#38d27a", 14); txt(c, "PORTANCE", X + 20, Y - 40 - 150 * o.up + 10, "#38d27a", 30); }
        if (o.speed > 0) { c.strokeStyle = "rgba(200,220,255,0.6)"; c.lineWidth = 5; for (var k = 0; k < 4; k++) { var xx = 70 + ((t * 300 * o.speed + k * 90) % 360); c.beginPath(); c.moveTo(xx, 120 + k * 120); c.lineTo(xx + 70 * o.speed, 120 + k * 120); c.stroke(); } }
        if (o.eq > 0) { c.globalAlpha = o.eq; txt(c, "=", 100, 560, "#38d27a", 60); txt(c, "PORTANCE = POIDS", 160, 560, "#38d27a", 34); c.globalAlpha = 1; }
        upd(p);
      }
      function pop(m, a) { m.visible = a > 0.01; m.scale.setScalar(Math.max(0.01, a)); }
"""
NAME=lambda n,a,b,t,col:(n,a,b,t,'neon',290,col)
S=lambda n,a,b,t,col,top=370:(n,a,b,t,'s',top,col)
def pan(drawcall, extra=''):
    return r"""
      var pf = mkCP(5.2, 4.24, PW, PH); pf.m.position.set(0, 0.0, 0); scene.add(pf.m);
"""+extra+r"""
      function renderAt(t) {
        if (t < T0 - 0.05 || t > T1 + 0.05) return;
        cam(t, 0, 0, 15.5, 0);
"""+drawcall+r"""
        renderer.render(scene, camera);
      }
"""
chips=[NAME("name",0.4,7.2,"COMMENT UN AVION TIENT EN L'AIR",'#4aa8ff'),S("c1",0.8,3.8,"UN AVION DE LIGNE : TRÈS LOURD",Y),S("c2",3.9,7.2,"CE QUI LE TIENT : LA PORTANCE",G)]
stage('stageA','va',0,7.3,"L'AVION",chips,pan(r"""
        drawPlane(pf, t, { down: ease(seg(t, 1.0, 1.8)), up: ease(seg(t, 4.0, 4.8)) * 0.0, bob: 6 * Math.sin(t * 1.4), speed: 0 });
        pop(pf.m, ease(seg(t, 0.2, 0.7)));"""),LIB2)
chips=[NAME("name",7.7,14.3,"LA FORME DE L'AILE",'#4aa8ff'),S("c1",8.9,10.6,"ARRONDIE À L'AVANT",Y),S("c2",10.7,12.5,"UN PEU BOMBÉE DESSUS",BL),S("c3",12.6,14.3,"INCLINÉE VERS LE HAUT",G)]
stage('stageB','vb',7.3,14.4,"L'AILE",chips,pan(r"""
        drawWing(pf, t, { flow: 0, defl: 0, pres: 0, arDown: 0, arUp: 0, labels: [["ARRONDIE", 150, 400, ease(seg(t, 9.2, 9.7))], ["BOMBÉE", 340, 215, ease(seg(t, 10.8, 11.3))], ["INCLINÉE", 530, 440, ease(seg(t, 12.2, 12.7))]] });
        pop(pf.m, ease(seg(t, 7.5, 8.0)));"""),LIB2)
chips=[NAME("name",14.7,21.1,"L'AIR EST DÉVIÉ VERS LE BAS",'#ffc41a'),S("c1",15.4,18.0,"L'AIR ARRIVE SUR L'AILE",Y),S("c2",18.2,21.1,"L'AILE DÉVIE L'AIR VERS LE BAS",BL)]
stage('stageC','vc',14.4,21.2,"L'AIR",chips,pan(r"""
        drawWing(pf, t, { flow: ease(seg(t, 14.8, 15.6)), defl: ease(seg(t, 18.9, 20.4)), pres: 0, arDown: ease(seg(t, 19.8, 20.5)), arUp: 0 });
        pop(pf.m, 1);"""),LIB2)
chips=[NAME("name",21.5,27.6,"ACTION ET RÉACTION",'#38d27a'),S("c1",21.7,25.0,"ON POUSSE L'AIR VERS LE BAS",Y),S("c2",25.1,27.6,"L'AIR POUSSE EN RETOUR",R)]
stage('stageD','vd',21.2,27.7,"LA RÉACTION",chips,pan(r"""
        drawWing(pf, t, { flow: 0.9, defl: 1, pres: 0, arDown: ease(seg(t, 21.9, 22.6)), arUp: ease(seg(t, 25.4, 26.6)) });
        pop(pf.m, 1);"""),LIB2)
chips=[NAME("name",28.0,35.9,"LA PRESSION CHANGE",'#4aa8ff'),S("c1",29.1,31.6,"AU-DESSUS : PRESSION BASSE",G),S("c2",31.7,33.4,"EN DESSOUS : PLUS ÉLEVÉE",R),S("c3",33.5,35.9,"L'AILE EST POUSSÉE VERS LE HAUT",Y)]
stage('stageE','ve',27.7,36.0,"LA PRESSION",chips,pan(r"""
        drawWing(pf, t, { flow: 0.5, defl: 1, pres: ease(seg(t, 29.2, 30.4)), arDown: 0, arUp: ease(seg(t, 33.6, 34.6)) });
        pop(pf.m, 1);"""),LIB2)
chips=[NAME("name",36.3,45.5,"LA PORTANCE",'#ffc41a'),S("c1",37.8,40.1,"PLUS VITE, PLUS DE PORTANCE",Y),S("c2",40.2,42.3,"LES MOTEURS DONNENT LA VITESSE",BL),S("c3",42.5,45.5,"PORTANCE = POIDS : IL RESTE EN L'AIR",G)]
stage('stageF','vf',36.0,45.6,"LA VITESSE",chips,pan(r"""
        var sp = 0.3 + 0.7 * ease(seg(t, 38.0, 40.0)); var up = 0.35 + 0.65 * ease(seg(t, 38.0, 40.4)); var dn = 1; up = up > 1 ? 1 : up;
        drawPlane(pf, t, { down: ease(seg(t, 36.4, 36.9)), up: ease(seg(t, 36.5, 37.2)) * (0.35 + 0.65 * ease(seg(t, 38.0, 40.4))), speed: 0.3 + 0.7 * ease(seg(t, 38.0, 40.0)), eq: ease(seg(t, 43.0, 43.6)), bob: 4 * Math.sin(t * 1.4) });
        pop(pf.m, 1);"""),LIB2)
chips=[S("s1",46.3,51.0,"UNE AILE QUI DÉVIE L'AIR",BL,290),S("s2",47.5,51.0,"UNE PRESSION PLUS BASSE DESSUS",Y,370),S("s3",48.9,51.0,"UNE VITESSE QUI FAIT LE RESTE",G,450)]
body=LIGHT+BASE+LIB2+r"""
      var pf = mkCP(5.2, 4.24, PW, PH); pf.m.position.set(0, 0.3, 0); scene.add(pf.m);
      function renderAt(t) {
        if (t < T0 - 0.05 || t > T1 + 0.05) return;
        cam(t, 0, 0, 15.5, 0);
        drawWing(pf, t, { flow: 0.7, defl: 1, pres: 0.7, arDown: 0.8, arUp: 1 });
        renderer.render(scene, camera);
      }
"""
final_stage(v,'stageG','vg',45.6,56.07,("LE RÉSUMÉ",51.1),("ET TOI ?",51.2),chips,49.7,51.1,(51.1,"Tu as déjà regardé<br>le décollage depuis<br>un hublot ?"),51.9,52.1,53.7,54.2,body)
st=[('stageA',0,7.3),('stageB',7.3,14.4),('stageC',14.4,21.2),('stageD',21.2,27.7),('stageE',27.7,36.0),('stageF',36.0,45.6),('stageG',45.6,56.07)]
make_index('avion',st,56.07,[],[3.0,6.0,9.5,12.5,16.0,19.5,23.0,26.5,29.5,33.5,37.0,40.5,43.5,47.0,51.2])
print('ok')
