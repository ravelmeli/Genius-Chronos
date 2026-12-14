import sys
sys.path.insert(0,'/tmp/claude-0/gen')
from libpan import *
from lib3 import L3
v=V('vpn',('assets/beads.js','assets/abs.js','assets/cab.js','assets/wd.js'))
stage=mkstage(v)
LIB2=JSC+L3+r"""
      function nphone(c, x, y) { c.fillStyle = "#1d2230"; rr(c, x - 28, y - 50, 56, 100, 10); c.fill(); c.fillStyle = "#2c4a85"; rr(c, x - 22, y - 40, 44, 78, 5); c.fill(); }
      function ncloud(c, x, y, col, lab) { c.fillStyle = col; c.beginPath(); c.arc(x - 24, y + 4, 22, 0, 6.3); c.arc(x + 2, y - 10, 28, 0, 6.3); c.arc(x + 28, y + 4, 22, 0, 6.3); c.fill(); c.fillRect(x - 24, y + 4, 52, 22); if (lab) txt(c, lab, x, y + 58, "#c7d3f0", 20, "center"); }
      function nsrv(c, x, y, col, lab) { c.fillStyle = col; for (var i = 0; i < 3; i++) { rr(c, x - 34, y - 46 + i * 32, 68, 26, 6); c.fill(); } c.fillStyle = "#0b1426"; for (var i = 0; i < 3; i++) c.fillRect(x - 24, y - 36 + i * 32, 10, 6); if (lab) txt(c, lab, x, y + 66, "#c7d3f0", 20, "center"); }
      function nsite(c, x, y, lab) { c.fillStyle = "#2c4a85"; rr(c, x - 44, y - 36, 88, 72, 8); c.fill(); c.fillStyle = "#0b1426"; c.fillRect(x - 38, y - 20, 76, 50); c.strokeStyle = "#4aa8ff"; c.lineWidth = 3; c.beginPath(); c.arc(x, y + 5, 16, 0, 6.3); c.stroke(); if (lab) txt(c, lab, x, y + 64, "#c7d3f0", 20, "center"); }
      function padlock(c, x, y, col) { c.fillStyle = col; rr(c, x - 14, y - 4, 28, 22, 4); c.fill(); c.strokeStyle = col; c.lineWidth = 5; c.beginPath(); c.arc(x, y - 4, 9, Math.PI, 0); c.stroke(); }
      function pipe(c, x1, x2, y, col, a) { c.save(); c.globalAlpha = a; c.fillStyle = col; rr(c, x1, y - 14, x2 - x1, 28, 14); c.fill(); c.restore(); }
      function packets(c, x1, x2, y, t, col, n, rev) { for (var i = 0; i < n; i++) { var q = ((t * 0.5 + i / n) % 1); if (rev) q = 1 - q; dot(c, x1 + (x2 - x1) * q, y, 7, col); } }
      function drawHook(p, t, o) {
        var c = p.c; base(c); nphone(c, 130, 330); nsite(c, 630, 330, "SITE");
        var a = ease(seg(t, 1.2, 2.4)); if (a > 0) { A(c, a); c.strokeStyle = "#4aa8ff"; c.lineWidth = 6; c.beginPath(); c.moveTo(380, 250); c.lineTo(440, 275); c.lineTo(440, 340); c.quadraticCurveTo(440, 400, 380, 425); c.quadraticCurveTo(320, 400, 320, 340); c.lineTo(320, 275); c.closePath(); c.stroke(); txt(c, "VPN", 380, 350, "#4aa8ff", 32, "center"); R1(c); }
        var m = ease(seg(t, 4.2, 5.2)); if (m > 0) { A(c, m); txt(c, "?", 380, 190, "#ffc41a", 90, "center"); R1(c); }
        upd(p);
      }
      function drawProblem(p, t, o) {
        var c = p.c; base(c); nphone(c, 80, 330);
        var a = ease(seg(t, 7.4, 8.4)); if (a > 0) { A(c, a); ncloud(c, 270, 320, "#3d5a99", "RÉSEAU"); pipe(c, 112, 230, 330, "#38d27a", 0.5); R1(c); }
        var b = ease(seg(t, 10.6, 11.6)); if (b > 0) { A(c, b); nsrv(c, 470, 320, "#3d5a99", "FOURNISSEUR"); pipe(c, 305, 430, 330, "#38d27a", 0.5); R1(c); }
        var s = ease(seg(t, 11.6, 12.6)); if (s > 0) { A(c, s); nsite(c, 670, 320, "SITE"); pipe(c, 510, 625, 330, "#38d27a", 0.5); R1(c); packets(c, 100, 640, 330, t, "#ffc41a", 5, false); }
        var v = ease(seg(t, 12.2, 13.4)); if (v > 0) { A(c, v); txt(c, "ILS VOIENT QUELS", 370, 150, "#ff5a5a", 24, "center"); txt(c, "SITES TU VISITES", 370, 182, "#ff5a5a", 24, "center"); R1(c); }
        var ip = ease(seg(t, 14.3, 15.3)); if (ip > 0) { A(c, ip); c.fillStyle = "#101c38"; rr(c, 330, 470, 400, 90, 14); c.fill(); txt(c, "TON ADRESSE IP", 530, 505, "#c7d3f0", 22, "center"); txt(c, "203.0.113.7 (EXEMPLE)", 530, 540, "#ffc41a", 24, "center"); R1(c); }
        upd(p);
      }
      function drawTunnel(p, t, o) {
        var c = p.c; base(c); nphone(c, 80, 330); nsrv(c, 640, 320, "#38d27a", "SERVEUR VPN"); ncloud(c, 360, 200, "#3d5a99", "RÉSEAU");
        var a = ease(seg(t, 19.8, 21.0)); if (a > 0) { A(c, a); padlock(c, 80, 250, "#ffc41a"); txt(c, "CHIFFRÉ ICI", 80, 405, "#ffc41a", 20, "center"); R1(c); }
        var k = ease(seg(t, 21.0, 23.0)); pipe(c, 115, 115 + 470 * k, 330, "#4aa8ff", 0.45);
        var d = ease(seg(t, 23.8, 25.0)); if (d > 0) { A(c, d); packets(c, 125, 590, 330, t, "#c7d3f0", 6, false); txt(c, "DONNÉES ILLISIBLES", 360, 460, "#c7d3f0", 24, "center"); R1(c); }
        var tn = ease(seg(t, 26.0, 27.0)); if (tn > 0) { A(c, tn); txt(c, "TUNNEL CHIFFRÉ", 360, 520, "#4aa8ff", 26, "center"); R1(c); }
        upd(p);
      }
      function drawRelay(p, t, o) {
        var c = p.c; base(c); nphone(c, 70, 330); nsrv(c, 340, 320, "#38d27a", "SERVEUR VPN"); nsite(c, 660, 320, "SITE");
        pipe(c, 100, 295, 330, "#4aa8ff", 0.45);
        var a = ease(seg(t, 31.4, 32.6)); if (a > 0) { A(c, a); padlock(c, 340, 150, "#ffc41a"); txt(c, "DÉCHIFFRE", 340, 205, "#ffc41a", 22, "center"); pipe(c, 390, 610, 330, "#c7d3f0", 0.45); packets(c, 395, 610, 330, t, "#ffc41a", 4, false); R1(c); }
        var b = ease(seg(t, 34.9, 36.7)); if (b > 0) { A(c, b); txt(c, "LA DEMANDE VIENT DU SERVEUR", 540, 120, "#c7d3f0", 22, "center"); R1(c); }
        var s = ease(seg(t, 37.0, 38.2)); if (s > 0) { A(c, s); c.fillStyle = "#101c38"; rr(c, 400, 500, 330, 100, 14); c.fill(); txt(c, "LE SITE VOIT :", 565, 535, "#c7d3f0", 22, "center"); txt(c, "ADRESSE DU SERVEUR", 565, 575, "#38d27a", 24, "center"); R1(c); var n = ease(seg(t, 38.5, 39.0)); A(c, n); txt(c, "PAS LA TIENNE", 160, 555, "#ff5a5a", 24, "center"); R1(c); }
        var r = ease(seg(t, 39.8, 40.8)); if (r > 0) { A(c, r); packets(c, 610, 395, 430, t, "#4aa8ff", 3, false); txt(c, "RÉPONSE CHIFFRÉE AU RETOUR", 500, 465, "#4aa8ff", 20, "center"); R1(c); }
        upd(p);
      }
      function drawLimits(p, t, o) {
        var c = p.c; base(c); nphone(c, 70, 330); nsrv(c, 330, 320, "#ffc41a", "FOURNISSEUR VPN"); nsite(c, 660, 320, "COMPTE");
        pipe(c, 100, 290, 330, "#4aa8ff", 0.4); pipe(c, 375, 615, 330, "#c7d3f0", 0.4);
        var a = ease(seg(t, 44.7, 46.0)); if (a > 0) { A(c, a); txt(c, "PAS INVISIBLE", 380, 90, "#ff5a5a", 30, "center"); R1(c); }
        var b = ease(seg(t, 46.6, 48.0)); if (b > 0) { A(c, b); txt(c, "LE VPN VOIT TON TRAFIC", 330, 180, "#ffc41a", 22, "center"); R1(c); }
        var d = ease(seg(t, 50.5, 52.0)); if (d > 0) { A(c, d); txt(c, "CONNECTÉ À TON COMPTE :", 560, 440, "#c7d3f0", 20, "center"); txt(c, "LE SITE SAIT QUE C'EST TOI", 560, 470, "#ff5a5a", 20, "center"); R1(c); }
        var e = ease(seg(t, 53.6, 55.0)); if (e > 0) { A(c, e); arrow(c, 100, 540, 300, 540, "#38d27a", 8); txt(c, "LA CONFIANCE SE DÉPLACE", 400, 590, "#38d27a", 24, "center"); R1(c); }
        upd(p);
      }
"""
chips=[NAME("name",0.4,5.7,"UN VPN CACHE TON ADRESSE",'#4aa8ff'),S("c1",1.0,3.8,"ET CE QUE TU FAIS EN LIGNE",Y),S("c2",4.0,5.7,"VRAIMENT ?",R)]
stage('stageA','va',0,5.88,"VPN",chips,pan(r"""
        drawHook(pf, t, {});"""),LIB2)
chips=[NAME("name",6.2,17.8,"D'ABORD, LE PROBLÈME",'#ffc41a'),S("c1",7.4,10.5,"TES DONNÉES PASSENT PAR LE RÉSEAU",Y),S("c2",10.6,14.1,"LE FOURNISSEUR VOIT LES SITES",R),S("c3",14.2,17.8,"CHAQUE SITE VOIT TON IP",BL)]
stage('stageB','vb',5.88,18.0,"LE PROBLÈME",chips,pan(r"""
        drawProblem(pf, t, {});"""),LIB2)
chips=[NAME("name",18.3,29.5,"ENSUITE, LE TUNNEL",'#38d27a'),S("c1",19.7,23.7,"LE VPN CHIFFRE SUR TON APPAREIL",Y),S("c2",23.8,29.5,"TUNNEL CHIFFRÉ JUSQU'AU SERVEUR",BL)]
stage('stageC','vc',18.0,29.72,"LE TUNNEL",chips,pan(r"""
        drawTunnel(pf, t, {});"""),LIB2)
chips=[NAME("name",30.0,43.0,"PUIS, LE RELAIS",'#4aa8ff'),S("c1",31.3,34.8,"LE SERVEUR DÉCHIFFRE ET ENVOIE",Y),S("c2",34.9,39.6,"LE SITE VOIT L'ADRESSE DU SERVEUR",G),S("c3",39.7,43.0,"LA RÉPONSE REVIENT CHIFFRÉE",BL)]
stage('stageD','vd',29.72,43.18,"LE RELAIS",chips,pan(r"""
        drawRelay(pf, t, {});"""),LIB2)
chips=[NAME("name",43.5,56.6,"ENFIN, LES LIMITES",'#ff5a5a'),S("c1",44.7,50.3,"PAS INVISIBLE : LE VPN VOIT TON TRAFIC",R),S("c2",50.4,53.4,"TON COMPTE TE RECONNAÎT",Y),S("c3",53.5,56.6,"LA CONFIANCE SE DÉPLACE",G)]
stage('stageE','ve',43.18,56.84,"LES LIMITES",chips,pan(r"""
        drawLimits(pf, t, {});"""),LIB2)
chips=[S("s1",57.7,61.45,"UN TUNNEL CHIFFRÉ",BL,290),S("s2",58.7,61.45,"UN SERVEUR RELAIS",Y,370),S("s3",59.7,61.45,"UNE ADRESSE QUI CHANGE",G,450)]
body=LIGHT+BASE+LIB2+r"""
      var pf = mkCP(5.2, 4.24, PW, PH); pf.m.position.set(0, 0.25, 0); scene.add(pf.m);
      function renderAt(t) {
        if (t < T0 - 0.05 || t > T1 + 0.05) return;
        cam(t, 0, 0, 15.5, 0);
        drawHook(pf, 0, {});
        renderer.render(scene, camera);
      }
"""
final_stage(v,'stageF','vf',56.84,66.2,("LE RÉSUMÉ",61.45),("ET TOI ?",61.6),chips,59.9,61.45,(61.6,"Tu utilises un VPN<br>sur ton téléphone ?"),62.3,62.5,63.81,64.63,body)
st=[('stageA',0,5.88),('stageB',5.88,18.0),('stageC',18.0,29.72),('stageD',29.72,43.18),('stageE',43.18,56.84),('stageF',56.84,66.2)]
make_index('vpn',st,66.2,[],[1.2,4.2,7.4,10.6,14.3,19.8,23.8,31.4,34.9,44.7,50.5,57.7,61.8])
print('ok')
