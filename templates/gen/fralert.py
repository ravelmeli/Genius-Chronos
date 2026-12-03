import sys
sys.path.insert(0,'/tmp/claude-0/gen')
from libpan import *
v=V('fralert',('assets/beads.js','assets/abs.js','assets/cab.js','assets/wd.js'))
stage=mkstage(v)
LIB2=JSC+r"""
      var TW = [[120, 300], [300, 200], [470, 330], [640, 220], [380, 440]];
      var PHN = [[90, 460], [200, 380], [300, 330], [420, 250], [520, 450], [600, 330], [680, 440], [240, 520]];
      function tower(c, x, y, lit) { c.fillStyle = lit ? "#ffc41a" : "#6b7a9c"; c.beginPath(); c.moveTo(x, y - 40); c.lineTo(x + 22, y + 24); c.lineTo(x - 22, y + 24); c.closePath(); c.fill(); c.fillStyle = lit ? "#fff" : "#9fb0d6"; c.beginPath(); c.arc(x, y - 44, 8, 0, 6.3); c.fill(); }
      function phone(c, x, y, s, col, fl) { c.fillStyle = col; rr(c, x - 14 * s, y - 24 * s, 28 * s, 48 * s, 5 * s); c.fill(); c.fillStyle = fl ? "#ff5a5a" : "#0b1426"; c.fillRect(x - 10 * s, y - 19 * s, 20 * s, 34 * s); }
      function drawMap(p, t, o) {
        var c = p.c; base(c);
        c.strokeStyle = "#13203d"; c.lineWidth = 2; for (var i = 1; i < 8; i++) { c.beginPath(); c.moveTo(i * 95, 20); c.lineTo(i * 95, 600); c.stroke(); } for (var j = 1; j < 6; j++) { c.beginPath(); c.moveTo(20, j * 100); c.lineTo(740, j * 100); c.stroke(); }
        var zone = o.zone || 0;
        if (zone > 0) { A(c, 0.35 * zone); c.fillStyle = "#ff8a2a"; c.beginPath(); c.ellipse(430, 330, 250, 170, 0, 0, 6.3); c.fill(); A(c, zone); c.strokeStyle = "#ff8a2a"; c.lineWidth = 6; c.setLineDash([16, 12]); c.beginPath(); c.ellipse(430, 330, 250, 170, 0, 0, 6.3); c.stroke(); c.setLineDash([]); R1(c); }
        function inZone(x, y) { return Math.pow((x - 430) / 250, 2) + Math.pow((y - 330) / 170, 2) < 1; }
        if (o.links > 0) { A(c, 0.6 * o.links); c.strokeStyle = "#7fb4ff"; c.lineWidth = 3; PHN.forEach(function (ph) { var b = 0, bd = 1e9; TW.forEach(function (w, k) { var d = Math.hypot(w[0] - ph[0], w[1] - ph[1]); if (d < bd) { bd = d; b = k; } }); c.beginPath(); c.moveTo(ph[0], ph[1]); c.lineTo(TW[b][0], TW[b][1]); c.stroke(); }); R1(c); }
        if (o.near > 0) { A(c, o.near); c.strokeStyle = "#ffc41a"; c.lineWidth = 6; c.beginPath(); c.arc(TW[2][0], TW[2][1] - 10, 48 + 6 * Math.sin(t * 6), 0, 6.3); c.stroke(); R1(c); }
        TW.forEach(function (w, k) { var lit = o.lit ? inZone(w[0], w[1]) : (o.near > 0 && k === 2); tower(c, w[0], w[1], lit || (o.all && true)); });
        if (o.rings > 0) { TW.forEach(function (w, k) { if (!inZone(w[0], w[1])) return; for (var q = 0; q < 3; q++) { var u = (o.rings + q / 3) % 1; c.strokeStyle = "rgba(255,196,26," + (0.8 * (1 - u)) + ")"; c.lineWidth = 5; c.beginPath(); c.arc(w[0], w[1] - 10, 20 + u * 200, 0, 6.3); c.stroke(); } }); }
        PHN.forEach(function (ph, i) { var fl = o.flash > 0 && inZone(ph[0], ph[1]) && ((t * 4 + i) % 1 < 0.6); phone(c, ph[0], ph[1], 1.0, inZone(ph[0], ph[1]) && o.zone > 0 ? "#ffd27a" : "#c7d3f0", fl || (o.flash > 0 && inZone(ph[0], ph[1]))); });
        if (o.sms > 0) { for (var i = 0; i < 4; i++) { var u = ease(seg(o.sms, i * 0.2, i * 0.2 + 0.25)); if (u <= 0) continue; A(c, u); c.fillStyle = "#38d6ff"; rr(c, 60 + i * 150, 70, 110, 46, 12); c.fill(); txt(c, "SMS", 115 + i * 150, 103, "#03242c", 28, "center"); R1(c); } A(c, ease(seg(o.sms, 0.8, 1))); c.strokeStyle = "#ff4d4d"; c.lineWidth = 12; c.beginPath(); c.moveTo(70, 50); c.lineTo(690, 140); c.moveTo(690, 50); c.lineTo(70, 140); c.stroke(); R1(c); }
        if (o.lbl && o.lbl[1] > 0) { A(c, o.lbl[1]); txt(c, o.lbl[0], 380, 580, "#ffc41a", 32, "center"); R1(c); }
        upd(p);
      }
      function drawPhone(p, t, o) {
        var c = p.c; base(c); var sh = o.alert > 0.5 ? 6 * Math.sin(t * 40) : 0;
        if (o.vib > 0) { A(c, o.vib); c.strokeStyle = "#ffc41a"; c.lineWidth = 6; for (var k = 0; k < 3; k++) { c.beginPath(); c.arc(380, 320, 250 + 25 * k + 10 * Math.sin(t * 20), -0.5, 0.5); c.stroke(); c.beginPath(); c.arc(380, 320, 250 + 25 * k + 10 * Math.sin(t * 20), Math.PI - 0.5, Math.PI + 0.5); c.stroke(); } R1(c); }
        c.save(); c.translate(380 + sh, 320); c.fillStyle = "#1d2230"; rr(c, -130, -250, 260, 500, 34); c.fill(); c.fillStyle = "#0e1c36"; rr(c, -112, -230, 224, 460, 22); c.fill();
        if (o.alert > 0) { A(c, o.alert); c.fillStyle = "#ff4d4d"; rr(c, -100, -150, 200, 130, 14); c.fill(); txt(c, "FR-ALERT", 0, -100, "#fff", 30, "center"); c.fillStyle = "#ffd0d0"; c.fillRect(-80, -75, 160, 10); c.fillRect(-80, -52, 120, 10); R1(c); }
        if (o.check > 0) { A(c, o.check); c.strokeStyle = "#38d27a"; c.lineWidth = 16; c.beginPath(); c.moveTo(-50, 90); c.lineTo(-10, 130); c.lineTo(60, 50); c.stroke(); R1(c); }
        c.restore();
        if (o.q > 0) { A(c, o.q); txt(c, "?", 640, 160, "#ffc41a", 140, "center"); R1(c); }
        upd(p);
      }
"""
chips=[NAME("name",0.4,9.7,"FR-ALERT",'#ff5a5a'),S("c1",1.5,5.2,"UNE ALERTE OFFICIELLE S'AFFICHE",Y),S("c2",5.3,8.2,"RIEN D'INSTALLÉ, PAS DE NUMÉRO",R),S("c3",8.3,9.7,"COMMENT ÇA MARCHE ?",BL)]
stage('stageA','ra',0,9.8,"L'ALERTE",chips,pan(r"""
        drawPhone(pf, t, { alert: ease(seg(t, 1.9, 2.4)), vib: (t > 0.6 && t < 3.6) ? 1 : 0, q: ease(seg(t, 8.3, 8.8)) });"""),LIB2)
chips=[NAME("name",10.2,17.0,"D'ABORD, LES ANTENNES",'#ffc41a'),S("c1",11.4,14.4,"RELIÉ À L'ANTENNE LA PLUS PROCHE",Y),S("c2",14.6,17.0,"LES ANTENNES DIFFUSENT LE MESSAGE",G)]
stage('stageB','rb',9.8,17.1,"LES ANTENNES",chips,pan(r"""
        drawMap(pf, t, { links: ease(seg(t, 11.0, 12.2)), near: ease(seg(t, 13.2, 13.8)), rings: t > 15.2 ? (t - 15.2) * 0.6 + 0.01 : 0, all: false, lit: false });"""),LIB2)
chips=[NAME("name",17.5,23.3,"LA ZONE",'#4aa8ff'),S("c1",18.8,21.0,"LES AUTORITÉS CHOISISSENT UN SECTEUR",Y),S("c2",21.1,23.3,"SEULES CES ANTENNES ENVOIENT",G)]
stage('stageC','rc',17.1,23.4,"LA ZONE",chips,pan(r"""
        drawMap(pf, t, { zone: ease(seg(t, 19.0, 20.4)), lit: t > 21.0, rings: 0, links: 0.3, lbl: ["AUTORITÉS", ease(seg(t, 18.9, 19.4))] });"""),LIB2)
chips=[NAME("name",23.9,32.8,"LA DIFFUSION",'#38d27a'),S("c1",25.0,28.1,"UN MESSAGE À TOUS LES TÉLÉPHONES",Y),S("c2",28.2,30.4,"EN MÊME TEMPS, COMME LA RADIO",BL),S("c3",30.5,32.8,"PAS UN SMS PAR NUMÉRO",R)]
stage('stageD','rd',23.4,32.9,"LA DIFFUSION",chips,pan(r"""
        drawMap(pf, t, { zone: 1, lit: true, rings: t > 25.3 ? (t - 25.3) * 0.5 : 0, flash: ease(seg(t, 27.4, 27.9)), sms: seg(t, 30.5, 32.4) });"""),LIB2)
chips=[NAME("name",33.3,38.4,"TON TÉLÉPHONE",'#ffc41a'),S("c1",34.7,36.5,"IL RECONNAÎT LE MESSAGE",Y),S("c2",36.6,38.4,"IL SONNE ET AFFICHE",G)]
stage('stageE','re',32.9,38.5,"LE TÉLÉPHONE",chips,pan(r"""
        drawPhone(pf, t, { alert: ease(seg(t, 36.7, 37.2)), vib: (t > 36.7 && t < 38.4) ? 1 : 0, check: ease(seg(t, 35.3, 35.9)) * (1 - ease(seg(t, 36.6, 36.8))) });"""),LIB2)
chips=[S("s1",38.9,43.8,"UNE ANTENNE QUI DIFFUSE",BL,290),S("s2",40.2,43.8,"UNE ZONE CHOISIE",Y,370),S("s3",41.3,43.8,"UN MESSAGE POUR TOUS",G,450)]
body=LIGHT+BASE+LIB2+r"""
      var pf = mkCP(5.2, 4.24, PW, PH); pf.m.position.set(0, 0.25, 0); scene.add(pf.m);
      function renderAt(t) {
        if (t < T0 - 0.05 || t > T1 + 0.05) return;
        cam(t, 0, 0, 15.5, 0);
        drawMap(pf, t, { zone: 1, lit: true, rings: (t * 0.5) % 1 + 0.01, flash: 1 });
        renderer.render(scene, camera);
      }
"""
final_stage(v,'stageF','rf',38.5,49.39,("LE RÉSUMÉ",43.8),("ET TOI ?",43.95),chips,42.4,43.8,(43.8,"Tu as déjà reçu<br>une alerte FR-Alert ?"),44.7,44.9,46.4,47.3,body)
st=[('stageA',0,9.8),('stageB',9.8,17.1),('stageC',17.1,23.4),('stageD',23.4,32.9),('stageE',32.9,38.5),('stageF',38.5,49.39)]
make_index('fralert',st,49.39,[],[2.0,5.0,8.5,12.5,15.5,19.0,21.0,25.5,27.5,31.0,34.5,36.7,40.0,44.0])
print('ok')
