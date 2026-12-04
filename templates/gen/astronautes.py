import sys
sys.path.insert(0,'/tmp/claude-0/gen')
from libpan import *
v=V('astronautes',('assets/beads.js','assets/abs.js','assets/cab.js','assets/wd.js'))
stage=mkstage(v)
LIB2=JSC+r"""
      function dot(c, x, y, r, col) { c.fillStyle = col; c.beginPath(); c.arc(x, y, r, 0, 6.3); c.fill(); }
      function astro(c, x, y, s, rot) { c.save(); c.translate(x, y); c.rotate(rot || 0); c.fillStyle = "#e4e8f2"; rr(c, -22 * s, -10 * s, 44 * s, 60 * s, 12 * s); c.fill(); dot(c, 0, -28 * s, 24 * s, "#e4e8f2"); c.fillStyle = "#1d3a6e"; rr(c, -15 * s, -38 * s, 30 * s, 20 * s, 8 * s); c.fill(); c.strokeStyle = "#e4e8f2"; c.lineWidth = 9 * s; c.beginPath(); c.moveTo(-22 * s, 0); c.lineTo(-44 * s, 28 * s); c.moveTo(22 * s, 0); c.lineTo(44 * s, -20 * s); c.moveTo(-10 * s, 48 * s); c.lineTo(-20 * s, 86 * s); c.moveTo(10 * s, 48 * s); c.lineTo(24 * s, 80 * s); c.stroke(); c.restore(); }
      function station(c, x, y, s) { c.fillStyle = "#c7d3f0"; rr(c, x - 36 * s, y - 14 * s, 72 * s, 28 * s, 8 * s); c.fill(); c.fillStyle = "#ffc41a"; c.fillRect(x - 110 * s, y - 28 * s, 60 * s, 56 * s); c.fillRect(x + 50 * s, y - 28 * s, 60 * s, 56 * s); c.strokeStyle = "#6b7a9c"; c.lineWidth = 3 * s; c.beginPath(); c.moveTo(x - 50 * s, y); c.lineTo(x - 36 * s, y); c.moveTo(x + 36 * s, y); c.lineTo(x + 50 * s, y); c.stroke(); }
      function earth(c, x, y, r) { c.fillStyle = "#1f5fbf"; c.beginPath(); c.arc(x, y, r, 0, 6.3); c.fill(); c.fillStyle = "#38d27a"; c.beginPath(); c.ellipse(x - r * 0.25, y - r * 0.4, r * 0.28, r * 0.16, 0.4, 0, 6.3); c.fill(); c.beginPath(); c.ellipse(x + r * 0.3, y - r * 0.1, r * 0.2, r * 0.3, -0.3, 0, 6.3); c.fill(); }
      function cross(c, x, y, s) { c.strokeStyle = "#ff4d4d"; c.lineWidth = 12; c.beginPath(); c.moveTo(x - s, y - s); c.lineTo(x + s, y + s); c.moveTo(x + s, y - s); c.lineTo(x - s, y + s); c.stroke(); }
      function drawFloat(p, t, o) {
        var c = p.c; base(c);
        for (var i = 0; i < 16; i++) dot(c, (i * 137) % 740 + 10, (i * 89) % 600 + 10, 2 + (i % 3), "rgba(255,255,255,0.5)");
        astro(c, 380 + 18 * Math.sin(t * 1.1), 270 + 22 * Math.sin(t * 0.9), 2.0, 0.35 * Math.sin(t * 0.7));
        if (o.q > 0) { A(c, o.q); txt(c, "PLUS DE GRAVITÉ ?", 380, 80, "#ffc41a", 44, "center"); R1(c); }
        if (o.no > 0) { A(c, o.no); cross(c, 380, 270, 90); txt(c, "FAUX", 380, 560, "#ff4d4d", 80, "center"); R1(c); }
        upd(p);
      }
      function drawGrav(p, t, o) {
        var c = p.c; base(c); earth(c, 380, 1130, 740);
        var a = ease(seg(t, 9.0, 9.8)); A(c, a); station(c, 380, 150, 1.1); R1(c);
        var k = ease(seg(t, 9.7, 10.6)); if (k > 0) { A(c, k); c.strokeStyle = "#c7d3f0"; c.lineWidth = 3; c.setLineDash([8, 8]); c.beginPath(); c.moveTo(150, 210); c.lineTo(150, 390); c.stroke(); c.setLineDash([]); txt(c, "400 KM", 165, 305, "#c7d3f0", 28); R1(c); }
        var g = ease(seg(t, 12.6, 13.6)); if (g > 0) { A(c, g); for (var i = 0; i < 3; i++) arrow(c, 350 + i * 100, 210, 350 + i * 100, 330, "#ffc41a", 10); txt(c, "GRAVITÉ", 450, 380, "#ffc41a", 32, "center"); R1(c); }
        var s = ease(seg(t, 15.2, 16.0)); if (s > 0) { A(c, s); txt(c, "PRESQUE COMME AU SOL", 380, 570, "#c7d3f0", 28, "center"); R1(c); }
        upd(p);
      }
      function drawFall(p, t, o) {
        var c = p.c; base(c);
        c.strokeStyle = "#3d5a99"; c.lineWidth = 4; c.beginPath(); c.moveTo(190, 40); c.lineTo(190, 130); c.stroke();
        var cut = o.cut, y = 130 + 330 * cut * cut;
        c.fillStyle = "#1d2230"; rr(c, 110, y, 160, 150, 10); c.fill(); astro(c, 190, y + 70 + (cut > 0 ? -10 * Math.min(1, cut * 3) : 0), 0.9, 0);
        if (cut > 0 && cut < 0.1) { c.strokeStyle = "#ff4d4d"; c.lineWidth = 6; c.beginPath(); c.moveTo(170, 120); c.lineTo(210, 140); c.stroke(); }
        var st = o.st; if (st > 0) { A(c, st); var yy = 120 + 320 * o.sf * o.sf; station(c, 570, yy, 0.9); c.restore && 0; for (var i = 0; i < 3; i++) arrow(c, 540 + i * 30, yy + 50, 540 + i * 30, yy + 100, "#ffc41a", 8); R1(c); }
        if (o.tag > 0) { A(c, o.tag); txt(c, "TOUT TOMBE ENSEMBLE", 530, 590, "#38d27a", 34, "center"); R1(c); }
        upd(p);
      }
      function drawOrbit(p, t, o) {
        var c = p.c; base(c); earth(c, 380, 310, 130);
        var R = 220, ang = o.ang;
        c.strokeStyle = "rgba(255,255,255,0.18)"; c.lineWidth = 3; c.setLineDash([6, 8]); c.beginPath(); c.arc(380, 310, R, 0, 6.3); c.stroke(); c.setLineDash([]);
        if (o.fall > 0) { A(c, 1); var y = 80 + 190 * o.fall; station(c, 380, y, 0.5); if (o.fall >= 1) { txt(c, "CRASH", 380, 420, "#ff4d4d", 40, "center"); } R1(c); }
        if (o.orb > 0) { A(c, o.orb); var x = 380 + R * Math.sin(ang), y2 = 310 - R * Math.cos(ang); station(c, x, y2, 0.5); var tx = Math.cos(ang), ty = Math.sin(ang); arrow(c, x, y2, x + tx * 90, y2 + ty * 90, "#ffc41a", 10); R1(c); }
        if (o.sp > 0) { A(c, o.sp); txt(c, "28 000 KM/H", 380, 600, "#ffc41a", 40, "center"); R1(c); }
        upd(p);
      }
      function drawWeight(p, t, o) {
        var c = p.c; base(c);
        txt(c, "SUR TERRE", 190, 60, "#c7d3f0", 28, "center"); txt(c, "EN ORBITE", 570, 60, "#c7d3f0", 28, "center");
        c.fillStyle = "#3d5a99"; c.fillRect(70, 470, 240, 30); astro(c, 190, 300, 1.4, 0);
        var a = ease(seg(t, 49.6, 50.4)); if (a > 0) { A(c, a); arrow(c, 190, 460, 190, 400, "#38d27a", 12); txt(c, "LE SOL POUSSE", 190, 540, "#38d27a", 26, "center"); R1(c); }
        c.strokeStyle = "#3d5a99"; c.lineWidth = 3; c.setLineDash([6, 8]); c.beginPath(); c.moveTo(380, 90); c.lineTo(380, 520); c.stroke(); c.setLineDash([]);
        var b = ease(seg(t, 52.0, 52.8)); var dy = 20 * Math.sin(t * 1.3);
        station(c, 570, 220 + dy, 0.7); astro(c, 570, 330 + dy, 1.1, 0.3 * Math.sin(t));
        if (b > 0) { A(c, b); txt(c, "RIEN NE POUSSE", 570, 540, "#ff5a5a", 26, "center"); R1(c); }
        var d = ease(seg(t, 55.0, 55.8)); if (d > 0) { A(c, d); for (var i = 0; i < 2; i++) arrow(c, 500 + i * 140, 420, 500 + i * 140, 470, "#ffc41a", 8); R1(c); txt(c, "ILS TOMBENT ENSEMBLE", 570, 590, "#ffc41a", 24, "center"); }
        upd(p);
      }
"""
chips=[NAME("name",0.4,7.9,"POURQUOI ILS FLOTTENT",'#4aa8ff'),S("c1",1.4,4.4,"ILS FLOTTENT DANS LA STATION",Y),S("c2",4.8,7.9,"PLUS DE GRAVITÉ ? FAUX",R)]
stage('stageA','aa',0,8.0,"ASTRONAUTES",chips,pan(r"""
        drawFloat(pf, t, { q: ease(seg(t, 3.0, 3.6)), no: ease(seg(t, 5.6, 6.2)) });"""),LIB2)
chips=[NAME("name",8.3,19.0,"D'ABORD, LA GRAVITÉ",'#ffc41a'),S("c1",9.7,12.8,"STATION À 400 KM D'ALTITUDE",Y),S("c2",13.0,15.6,"LA GRAVITÉ Y EST BIEN PRÉSENTE",G),S("c3",15.8,19.0,"PRESQUE AUSSI FORTE QU'AU SOL",BL)]
stage('stageB','ab',8.0,19.1,"LA GRAVITÉ",chips,pan(r"""
        drawGrav(pf, t, {});"""),LIB2)
chips=[NAME("name",19.4,32.8,"LA CHUTE",'#e8503a'),S("c1",21.0,26.5,"UN ASCENSEUR EN CHUTE LIBRE",Y),S("c2",26.8,30.5,"LA STATION TOMBE AUSSI",R),S("c3",30.7,32.8,"TOUT TOMBE ENSEMBLE",G)]
stage('stageC','ac',19.1,32.9,"LA CHUTE",chips,pan(r"""
        drawFall(pf, t, { cut: seg(t, 22.0, 25.5), st: ease(seg(t, 26.6, 27.4)), sf: seg(t, 27.5, 31.0), tag: ease(seg(t, 30.9, 31.6)) });"""),LIB2)
chips=[NAME("name",33.2,48.8,"LA VITESSE",'#38d27a'),S("c1",34.6,38.5,"TOMBER SEULEMENT : CRASH",R),S("c2",38.8,42.5,"UNE GRANDE VITESSE LATÉRALE",Y),S("c3",42.7,46.0,"LA TERRE COURBE SOUS ELLE",BL),S("c4",46.2,48.8,"ELLE TOMBE SANS JAMAIS ARRIVER",G)]
stage('stageD','ad',32.9,48.9,"L'ORBITE",chips,pan(r"""
        drawOrbit(pf, t, { fall: seg(t, 34.8, 37.8) * (t < 38.6 ? 1 : 0), orb: ease(seg(t, 38.8, 39.4)), ang: (t - 38.8) * 0.45, sp: ease(seg(t, 40.5, 41.2)) });"""),LIB2)
chips=[NAME("name",49.3,59.8,"LE POIDS",'#ffc41a'),S("c1",50.2,52.6,"SUR TERRE, LE SOL TE POUSSE",G),S("c2",52.8,56.0,"EN ORBITE, RIEN NE POUSSE",R),S("c3",56.2,59.8,"TOUT LE MONDE TOMBE ENSEMBLE",BL)]
stage('stageE','ae',48.9,59.9,"LE POIDS",chips,pan(r"""
        drawWeight(pf, t, {});"""),LIB2)
chips=[S("s1",60.3,66.3,"UNE GRAVITÉ BIEN PRÉSENTE",BL,290),S("s2",61.9,66.3,"UNE CHUTE SANS FIN",Y,370),S("s3",63.2,66.3,"UNE VITESSE QUI RATE LA TERRE",G,450)]
body=LIGHT+BASE+LIB2+r"""
      var pf = mkCP(5.2, 4.24, PW, PH); pf.m.position.set(0, 0.25, 0); scene.add(pf.m);
      function renderAt(t) {
        if (t < T0 - 0.05 || t > T1 + 0.05) return;
        cam(t, 0, 0, 15.5, 0);
        drawFloat(pf, t, { q: 0, no: 0 });
        renderer.render(scene, camera);
      }
"""
final_stage(v,'stageF','af',59.9,71.68,("LE RÉSUMÉ",66.4),("ET TOI ?",66.56),chips,65.0,66.4,(66.4,"Tu t'imaginais qu'il n'y<br>avait plus de gravité<br>là-haut ?"),67.3,67.5,69.1,69.9,body)
st=[('stageA',0,8.0),('stageB',8.0,19.1),('stageC',19.1,32.9),('stageD',32.9,48.9),('stageE',48.9,59.9),('stageF',59.9,71.68)]
make_index('astronautes',st,71.68,[],[3.0,6.0,9.0,13.0,16.0,22.0,27.0,31.0,35.0,39.0,43.0,50.0,53.0,56.0,61.0,66.6])
print('ok')
