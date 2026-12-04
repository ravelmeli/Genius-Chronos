import sys
sys.path.insert(0,'/tmp/claude-0/gen')
from libpan import *
v=V('fauxsite',('assets/beads.js','assets/abs.js','assets/cab.js','assets/wd.js'))
stage=mkstage(v)
LIB2=JSC+r"""
      function dot(c, x, y, r, col) { c.fillStyle = col; c.beginPath(); c.arc(x, y, r, 0, 6.3); c.fill(); }
      function cross(c, x, y, s) { c.strokeStyle = "#ff4d4d"; c.lineWidth = 12; c.beginPath(); c.moveTo(x - s, y - s); c.lineTo(x + s, y + s); c.moveTo(x + s, y - s); c.lineTo(x - s, y + s); c.stroke(); }
      function check(c, x, y, s) { c.strokeStyle = "#38d27a"; c.lineWidth = 10; c.beginPath(); c.moveTo(x - s, y); c.lineTo(x - s * 0.3, y + s * 0.7); c.lineTo(x + s, y - s * 0.7); c.stroke(); }
      function win(c, x, y, w, h, addr, col, tag) { c.fillStyle = "#101c38"; rr(c, x, y, w, h, 14); c.fill(); c.fillStyle = "#1d2a4d"; rr(c, x, y, w, 46, 14); c.fill(); c.fillStyle = "#0b1426"; rr(c, x + 14, y + 8, w - 28, 30, 12); c.fill(); txt(c, addr, x + 28, y + 30, col, 22); c.fillStyle = "#2c4a85"; c.fillRect(x + 20, y + 66, 90, 22); c.fillStyle = "#4aa8ff"; c.fillRect(x + 20, y + 100, w - 40, 14); c.fillRect(x + 20, y + 124, w - 120, 14); c.fillStyle = "#e4e8f2"; rr(c, x + 20, y + 152, w - 40, 26, 8); c.fill(); }
      function drawSms(p, t, o) {
        var c = p.c; base(c); c.fillStyle = "#1d2230"; rr(c, 220, 30, 320, 560, 28); c.fill(); c.fillStyle = "#0e1c36"; rr(c, 236, 60, 288, 500, 16); c.fill();
        var a = ease(seg(t, 1.4, 2.2)); if (a > 0) { A(c, a); c.fillStyle = "#4aa8ff"; rr(c, 252, 100, 256, 120, 16); c.fill(); txt(c, "BANQUE", 270, 135, "#0b1426", 24); txt(c, "COMPTE BLOQUÉ", 270, 180, "#0b1426", 26); R1(c); }
        var u = ease(seg(t, 4.9, 5.6)); if (u > 0) { A(c, u); txt(c, "URGENT !", 380, 290, "#ffc41a", 44, "center"); R1(c); }
        var f = ease(seg(t, 7.3, 8.0)); if (f > 0) { A(c, f); c.fillStyle = "#e4e8f2"; rr(c, 262, 340, 236, 40, 8); c.fill(); rr(c, 262, 400, 236, 40, 8); c.fill(); txt(c, "IDENTIFIANT", 275, 368, "#33405f", 20); txt(c, "••••••••", 275, 428, "#33405f", 26); R1(c); }
        var l = ease(seg(t, 8.6, 9.2)); if (l > 0) { A(c, l); txt(c, "TROP TARD", 380, 520, "#ff5a5a", 50, "center"); R1(c); }
        upd(p);
      }
      function drawSend(p, t, o) {
        var c = p.c; base(c); var N = ["BANQUE", "LIVREUR", "ADMINISTRATION"], cols = ["#4aa8ff", "#ffc41a", "#38d27a"], tm = [17.0, 18.0, 18.9];
        for (var i = 0; i < 3; i++) { var a = ease(seg(t, tm[i], tm[i] + 0.5)); if (a <= 0) continue; A(c, a); c.fillStyle = cols[i]; rr(c, 70, 100 + i * 120, 420, 90, 18); c.fill(); txt(c, N[i], 280, 158 + i * 120, "#0b1426", 32, "center"); R1(c); }
        var m = ease(seg(t, 14.0, 14.8)) * (1 - ease(seg(t, 16.8, 17.2))); if (m > 0) { A(c, m); txt(c, "EMAIL / SMS", 380, 310, "#c7d3f0", 50, "center"); R1(c); }
        var u = ease(seg(t, 20.4, 21.2)); if (u > 0) { A(c, u); dot(c, 620, 300, 80, "#e8503a"); c.strokeStyle = "#fff"; c.lineWidth = 8; c.beginPath(); c.moveTo(620, 300); c.lineTo(620, 245); c.moveTo(620, 300); c.lineTo(665, 320); c.stroke(); txt(c, "URGENCE", 620, 430, "#ff5a5a", 30, "center"); R1(c); }
        upd(p);
      }
      function drawSites(p, t, o) {
        var c = p.c; base(c);
        var a = ease(seg(t, 25.0, 25.8)); A(c, a); win(c, 40, 40, 680, 220, "https://ma-banque.fr", "#38d27a"); txt(c, "VRAI", 640, 80, "#38d27a", 26, "right"); R1(c);
        var b = ease(seg(t, 26.4, 27.2)); if (b > 0) { A(c, b); win(c, 40, 330, 680, 220, "https://ma-bangue.fr", "#ff5a5a"); txt(c, "FAUX", 640, 370, "#ff5a5a", 26, "right"); R1(c); }
        var d = ease(seg(t, 31.6, 32.4)); if (d > 0) { A(c, d); txt(c, "UN CARACTÈRE CHANGE : q → g", 380, 600, "#ffc41a", 28, "center"); R1(c); }
        upd(p);
      }
      function drawForm(p, t, o) {
        var c = p.c; base(c);
        c.fillStyle = "#101c38"; rr(c, 40, 150, 330, 330, 16); c.fill(); txt(c, "FAUX SITE", 205, 190, "#ff5a5a", 26, "center");
        var a = ease(seg(t, 38.0, 38.6)); if (a > 0) { A(c, a); c.fillStyle = "#e4e8f2"; rr(c, 65, 230, 280, 44, 8); c.fill(); rr(c, 65, 300, 280, 44, 8); c.fill(); txt(c, "IDENTIFIANT", 80, 260, "#33405f", 20); txt(c, "••••••••", 80, 332, "#33405f", 26); R1(c); }
        var s = ease(seg(t, 40.6, 41.4)); if (s > 0) { A(c, s); arrow(c, 380, 315, 520, 315, "#ff5a5a", 12); c.fillStyle = "#ff5a5a"; rr(c, 530, 240, 190, 150, 18); c.fill(); txt(c, "ESCROCS", 625, 325, "#0b1426", 30, "center"); R1(c); }
        var x = ease(seg(t, 42.0, 42.8)); if (x > 0) { A(c, x); cross(c, 625, 520, 40); txt(c, "PAS LA VRAIE ENTREPRISE", 380, 590, "#c7d3f0", 24, "center"); R1(c); }
        upd(p);
      }
      function drawUse(p, t, o) {
        var c = p.c; base(c);
        c.fillStyle = "#ff5a5a"; rr(c, 40, 230, 190, 120, 18); c.fill(); txt(c, "ESCROCS", 135, 300, "#0b1426", 28, "center");
        c.fillStyle = "#38d27a"; rr(c, 530, 230, 190, 120, 18); c.fill(); txt(c, "VRAI SITE", 625, 300, "#0b1426", 28, "center");
        var a = ease(seg(t, 46.4, 47.6)); if (a > 0) { A(c, a); arrow(c, 240, 290, 520, 290, "#ffc41a", 12); txt(c, "IDENTIFIANTS", 380, 260, "#ffc41a", 24, "center"); R1(c); }
        var b = ease(seg(t, 49.0, 49.8)); if (b > 0) { A(c, b); c.fillStyle = "#1d2230"; rr(c, 330, 410, 100, 170, 14); c.fill(); c.fillStyle = "#4aa8ff"; rr(c, 342, 430, 76, 40, 8); c.fill(); txt(c, "CODE SMS", 380, 395, "#4aa8ff", 24, "center"); R1(c); }
        var d = ease(seg(t, 51.0, 51.8)); if (d > 0) { A(c, d); arrow(c, 330, 500, 150, 360, "#ff5a5a", 10); txt(c, "DONNÉ AUX ESCROCS", 380, 610, "#ff5a5a", 24, "center"); R1(c); }
        upd(p);
      }
      function drawProt(p, t, o) {
        var c = p.c; base(c);
        var R = [["PAS DE CLIC SUR LE LIEN", 55.8, 1], ["SITE OFFICIEL TOI-MÊME", 58.0, 1], ["LIS L'ADRESSE", 60.6, 1], ["MÉFIE-TOI DE L'URGENCE", 64.0, 1], ["CADENAS ≠ PREUVE", 66.4, 0]];
        R.forEach(function (r, i) { var a = ease(seg(t, r[1], r[1] + 0.5)); if (a <= 0) return; var y = 40 + i * 75; A(c, a); c.fillStyle = "#101c38"; rr(c, 30, y, 700, 62, 14); c.fill(); if (r[2]) check(c, 70, y + 32, 18); else cross(c, 70, y + 31, 14); txt(c, r[0], 110, y + 40, "#e4e8f2", 26); R1(c); });
        var u = ease(seg(t, 62.4, 63.2)); if (u > 0) { A(c, u); txt(c, "https://", 40, 450, "#6b7a9c", 34); txt(c, "ma-banque.fr", 190, 450, "#38d27a", 40); txt(c, "/…", 470, 450, "#6b7a9c", 34); c.strokeStyle = "#38d27a"; c.lineWidth = 5; c.beginPath(); c.moveTo(190, 465); c.lineTo(465, 465); c.stroke(); R1(c); }
        upd(p);
      }
"""
chips=[NAME("name",0.4,12.3,"COMMENT UN FAUX SITE VOLE",'#e8503a'),S("c1",1.4,4.7,"UN MESSAGE DE TA BANQUE",BL),S("c2",4.9,7.2,"AGIR TOUT DE SUITE",Y),S("c3",7.3,12.3,"TU ENTRES TON MOT DE PASSE",R)]
stage('stageA','fa',0,12.4,"FAUX SITE",chips,pan(r"""
        drawSms(pf, t, {});"""),LIB2)
chips=[NAME("name",12.8,23.2,"D'ABORD, LE MESSAGE",'#ffc41a'),S("c1",13.8,16.8,"UN EMAIL OU UN SMS",BL),S("c2",17.0,20.2,"UNE ORGANISATION QUE TU CONNAIS",Y),S("c3",20.4,23.2,"IL CRÉE DE L'URGENCE",R)]
stage('stageB','fb',12.4,23.3,"LE MESSAGE",chips,pan(r"""
        drawSend(pf, t, {});"""),LIB2)
chips=[NAME("name",23.7,35.3,"ENSUITE, LE FAUX SITE",'#4aa8ff'),S("c1",25.0,29.8,"LOGO ET COULEURS COPIÉS",Y),S("c2",30.0,31.5,"À L'ŒIL, C'EST LE MÊME",G),S("c3",31.7,35.3,"MAIS L'ADRESSE EST DIFFÉRENTE",R)]
stage('stageC','fc',23.3,35.4,"LE FAUX SITE",chips,pan(r"""
        drawSites(pf, t, {});"""),LIB2)
chips=[NAME("name",35.8,43.5,"PUIS, LE FORMULAIRE",'#38d27a'),S("c1",37.0,40.4,"TU SAISIS TES IDENTIFIANTS",Y),S("c2",40.6,43.5,"ENVOYÉS AUX ESCROCS",R)]
stage('stageD','fd',35.4,43.6,"LE FORMULAIRE",chips,pan(r"""
        drawForm(pf, t, {});"""),LIB2)
chips=[NAME("name",44.0,53.2,"ENFIN, L'USAGE",'#ffc41a'),S("c1",45.0,48.0,"ESSAYÉS SUR LE VRAI SITE",Y),S("c2",48.2,53.2,"LE CODE REÇU PAR SMS AUSSI",R)]
stage('stageE','fe',43.6,53.3,"L'USAGE",chips,pan(r"""
        drawUse(pf, t, {});"""),LIB2)
chips=[NAME("name",53.7,69.0,"COMMENT TE PROTÉGER",'#38d27a'),S("c1",55.6,58.0,"NE CLIQUE PAS SUR LE LIEN",R),S("c2",58.2,62.2,"OUVRE LE SITE OFFICIEL",G),S("c3",62.4,66.0,"REGARDE L'ADRESSE",BL),S("c4",66.2,69.0,"LE CADENAS NE PROUVE RIEN",Y)]
stage('stageF','ff',53.3,69.1,"PROTECTION",chips,pan(r"""
        drawProt(pf, t, {});"""),LIB2)
chips=[S("s1",69.5,75.1,"UN MESSAGE QUI PRESSE",BL,290),S("s2",70.8,75.1,"UN FAUX SITE IDENTIQUE",Y,370),S("s3",72.0,75.1,"UN FORMULAIRE QUI ENVOIE AUX ESCROCS",R,450)]
body=LIGHT+BASE+LIB2+r"""
      var pf = mkCP(5.2, 4.24, PW, PH); pf.m.position.set(0, 0.25, 0); scene.add(pf.m);
      function renderAt(t) {
        if (t < T0 - 0.05 || t > T1 + 0.05) return;
        cam(t, 0, 0, 15.5, 0);
        drawSms(pf, 0, {});
        renderer.render(scene, camera);
      }
"""
final_stage(v,'stageG','fg',69.1,80.38,("LE RÉSUMÉ",75.2),("ET TOI ?",75.36),chips,73.8,75.2,(75.2,"Tu as déjà reçu un faux<br>message de ta banque ?"),76.1,76.3,77.65,78.45,body)
st=[('stageA',0,12.4),('stageB',12.4,23.3),('stageC',23.3,35.4),('stageD',35.4,43.6),('stageE',43.6,53.3),('stageF',53.3,69.1),('stageG',69.1,80.38)]
make_index('fauxsite',st,80.38,[],[1.4,4.9,8.6,14.0,17.0,20.4,25.0,26.4,31.6,38.0,40.6,46.4,49.0,55.8,58.0,60.6,64.0,66.4,70.0,75.4])
print('ok')
