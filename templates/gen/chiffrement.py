import sys
sys.path.insert(0,'/tmp/claude-0/gen')
from libpan import *
v=V('chiffrement',('assets/beads.js','assets/abs.js','assets/cab.js','assets/wd.js'))
stage=mkstage(v)
LIB2=JSC+r"""
      function lock(c, x, y, s, open, col) { c.strokeStyle = col; c.lineWidth = 12 * s; c.beginPath(); c.arc(x, y - 30 * s, 34 * s, Math.PI, open ? 0.2 : 0); if (!open) c.lineTo(x + 34 * s, y); c.stroke(); c.fillStyle = col; rr(c, x - 55 * s, y, 110 * s, 80 * s, 14 * s); c.fill(); c.fillStyle = "#0b1426"; c.beginPath(); c.arc(x, y + 34 * s, 10 * s, 0, 6.3); c.fill(); }
      function keyI(c, x, y, s, col) { c.strokeStyle = col; c.fillStyle = col; c.lineWidth = 12 * s; c.beginPath(); c.arc(x, y, 30 * s, 0, 6.3); c.stroke(); c.beginPath(); c.moveTo(x + 30 * s, y); c.lineTo(x + 130 * s, y); c.stroke(); c.fillRect(x + 100 * s, y, 12 * s, 36 * s); c.fillRect(x + 122 * s, y, 12 * s, 26 * s); }
      function shield(c, x, y, s, col, crack) { c.fillStyle = col; c.beginPath(); c.moveTo(x, y - 90 * s); c.lineTo(x + 75 * s, y - 60 * s); c.lineTo(x + 70 * s, y + 20 * s); c.quadraticCurveTo(x + 60 * s, y + 80 * s, x, y + 105 * s); c.quadraticCurveTo(x - 60 * s, y + 80 * s, x - 70 * s, y + 20 * s); c.lineTo(x - 75 * s, y - 60 * s); c.closePath(); c.fill(); if (crack > 0) { A(c, crack); c.strokeStyle = "#0b1426"; c.lineWidth = 8; c.beginPath(); c.moveTo(x - 10, y - 80 * s); c.lineTo(x + 20, y - 30 * s); c.lineTo(x - 15, y + 5); c.lineTo(x + 15, y + 60 * s); c.stroke(); R1(c); } }
      function envelope(c, x, y, w, col, label, lcol) { c.fillStyle = col; rr(c, x - w / 2, y - w * 0.3, w, w * 0.6, 10); c.fill(); c.strokeStyle = "#0b1426"; c.lineWidth = 4; c.beginPath(); c.moveTo(x - w / 2 + 6, y - w * 0.3 + 6); c.lineTo(x, y + 4); c.lineTo(x + w / 2 - 6, y - w * 0.3 + 6); c.stroke(); if (label) txt(c, label, x, y + w * 0.22, lcol || "#0b1426", 26, "center"); }
      function scr(t, s, k) { var ch = "#X7QZ9K2@%&A8W3L"; var o = ""; for (var i = 0; i < s.length; i++) { o += ch.charAt((i * 7 + Math.floor(t * 8) * (k || 0) + i * 3) % ch.length); } return o; }
      function drawNet(p, t, o) {
        var c = p.c; base(c);
        c.fillStyle = "#c7d3f0"; rr(c, 60, 280, 90, 150, 12); c.fill(); c.fillStyle = "#0b1426"; rr(c, 70, 296, 70, 110, 6); c.fill(); rr(c, 610, 280, 90, 150, 12); c.fillStyle = "#c7d3f0"; c.fill(); c.fillStyle = "#0b1426"; rr(c, 620, 296, 70, 110, 6); c.fill();
        c.strokeStyle = "#2f4a80"; c.lineWidth = 5; c.setLineDash([14, 10]); c.beginPath(); c.moveTo(150, 340); c.quadraticCurveTo(380, 180, 610, 340); c.stroke(); c.setLineDash([]);
        var u = o.pos; var ex = (1 - u) * (1 - u) * 150 + 2 * (1 - u) * u * 380 + u * u * 610, ey = (1 - u) * (1 - u) * 340 + 2 * (1 - u) * u * 180 + u * u * 340;
        if (u > 0 && u < 1) envelope(c, ex, ey, 90, o.enc ? "#ffc41a" : "#e4e8f2", o.enc ? scr(t, "ABCD", 0) : "SALUT", "#0b1426");
        if (o.ia > 0) { A(c, o.ia); c.fillStyle = "#b26bff"; rr(c, 300, 60, 160, 90, 18); c.fill(); txt(c, "IA", 380, 122, "#fff", 56, "center"); R1(c); }
        if (o.shield > 0) { A(c, o.shield); shield(c, 380, 430, 0.9, "#4aa8ff", o.crack); R1(c); }
        if (o.q > 0) { A(c, o.q); txt(c, "?", 520, 470, "#ffc41a", 140, "center"); R1(c); }
        upd(p);
      }
      function drawEnc(p, t, o) {
        var c = p.c; base(c);
        var sc = o.sc; var plain = "BONJOUR", cur = "";
        for (var i = 0; i < plain.length; i++) cur += (i / plain.length < sc) ? "#X7QZ9K2@%&".charAt((i * 5 + Math.floor(t * 10) * 0) % 11) : plain.charAt(i);
        txt(c, o.lbl1, 380, 100, "#c7d3f0", 30, "center");
        c.fillStyle = "#14203e"; rr(c, 120, 140, 520, 130, 20); c.fill(); txt(c, cur, 380, 230, sc > 0.99 ? "#ffc41a" : "#e4e8f2", 72, "center");
        if (o.arrow > 0) { A(c, o.arrow); arrow(c, 380, 290, 380, 380, "#7fb4ff", 12); R1(c);keyI(c, 250, 470, 1.2, "#ffc41a"); A(c, 1); }
        if (o.nokey > 0) { A(c, o.nokey); c.strokeStyle = "#ff4d4d"; c.lineWidth = 14; c.beginPath(); c.arc(300, 480, 70, 0, 6.3); c.moveTo(250, 430); c.lineTo(350, 530); c.stroke(); txt(c, "SANS LA CLÉ", 480, 495, "#ff7a7a", 32); R1(c); }
        upd(p);
      }
      function drawKeys(p, t, o) {
        var c = p.c; base(c);
        A(c, o.pub); lock(c, 190, 150, 1.1, o.open, "#4aa8ff"); txt(c, "CLÉ PUBLIQUE", 190, 330, "#4aa8ff", 28, "center"); txt(c, "TOUT LE MONDE", 190, 365, "#9fb4e0", 24, "center"); R1(c);
        A(c, o.priv);keyI(c, 470, 150, 1.0, "#ffc41a"); txt(c, "CLÉ PRIVÉE", 560, 235, "#ffc41a", 28, "center"); txt(c, "TOI SEUL", 560, 270, "#c9a23c", 24, "center"); R1(c);
        if (o.msg > 0) { A(c, o.msg); envelope(c, 380, 480, 120, "#e4e8f2", o.locked ? "***" : "SALUT"); if (o.locked) { lock(c, 380, 440, 0.55, false, "#4aa8ff"); } R1(c); }
        if (o.use > 0) { A(c, o.use); arrow(c, 540, 280, 430, 440, "#ffc41a", 10); R1(c); }
        upd(p);
      }
      function drawCalc(p, t, o) {
        var c = p.c; base(c);
        txt(c, "CLÉ PUBLIQUE", 160, 120, "#4aa8ff", 28, "center"); txt(c, "CLÉ PRIVÉE ?", 600, 120, "#ffc41a", 28, "center");
        c.strokeStyle = "#2f4a80"; c.lineWidth = 6; c.setLineDash([10, 10]); c.beginPath(); c.moveTo(250, 112); c.lineTo(500, 112); c.stroke(); c.setLineDash([]);
        c.fillStyle = "#14203e"; rr(c, 90, 250, 580, 70, 20); c.fill(); c.fillStyle = o.fast ? "#38d27a" : "#ffc41a"; rr(c, 90, 250, Math.max(24, 580 * o.bar), 70, 20); c.fill();
        txt(c, o.fast ? "VITE" : "TROP LONG…", 380, 370, o.fast ? "#38d27a" : "#ff7a7a", 36, "center");
        c.fillStyle = "#c7d3f0"; rr(c, 280, 440, 200, 110, 14); c.fill(); c.fillStyle = "#0b1426"; rr(c, 292, 452, 176, 78, 8); c.fill(); txt(c, o.mach, 380, 578, "#9fb4e0", 26, "center");
        if (o.shield > 0) { A(c, o.shield); shield(c, 640, 480, 0.55, "#38d27a", 0); shield(c, 640, 480, 0.7, "rgba(56,210,122,0.35)", 0); R1(c); }
        upd(p);
      }
"""
chips=[NAME("name",0.4,11.6,"COMMENT TES DONNÉES SONT PROTÉGÉES",'#4aa8ff'),S("c1",1.0,4.8,"MESSAGES, PAIEMENTS, MOTS DE PASSE",Y),S("c2",4.9,8.6,"L'IA FRAGILISERAIT LA PROTECTION ?",R),S("c3",8.8,11.6,"COMMENT SONT-ELLES PROTÉGÉES ?",BL)]
stage('stageA','ca',0,11.7,"INTERNET",chips,pan(r"""
        drawNet(pf, t, { pos: seg(t, 0.8, 3.6), enc: false, ia: ease(seg(t, 5.3, 5.8)) * (1 - ease(seg(t, 8.6, 9.0))), shield: ease(seg(t, 7.8, 8.3)), crack: ease(seg(t, 6.0, 7.5)) * (1 - ease(seg(t, 9.0, 9.2))), q: ease(seg(t, 9.0, 9.5)) });"""),LIB2)
chips=[NAME("name",12.1,18.7,"D'ABORD, LE CHIFFREMENT",'#ffc41a'),S("c1",13.7,16.4,"UN MESSAGE ILLISIBLE",Y),S("c2",16.5,18.7,"SANS LA CLÉ, PERSONNE NE LIT",G)]
stage('stageB','cb',11.7,18.8,"LE CHIFFREMENT",chips,pan(r"""
        drawEnc(pf, t, { sc: ease(seg(t, 14.0, 15.6)), lbl1: t < 14.0 ? "MESSAGE" : "MESSAGE CHIFFRÉ", arrow: 0, nokey: ease(seg(t, 16.8, 17.4)) });"""),LIB2)
chips=[NAME("name",19.3,27.3,"DEUX CLÉS",'#4aa8ff'),S("c1",20.6,23.8,"CLÉ PUBLIQUE : POUR FERMER",Y),S("c2",24.0,27.3,"CLÉ PRIVÉE : POUR OUVRIR",G)]
stage('stageC','cc',18.8,27.4,"LES CLÉS",chips,pan(r"""
        var lockd = t < 26.3;
        drawKeys(pf, t, { pub: ease(seg(t, 19.9, 20.5)), priv: ease(seg(t, 24.3, 24.9)), open: t > 26.3, msg: ease(seg(t, 22.0, 22.5)), locked: t > 22.9 && t < 26.4, use: ease(seg(t, 25.9, 26.4)) * (1 - ease(seg(t, 26.8, 27.2))) });"""),LIB2)
chips=[NAME("name",27.9,35.8,"LE CALCUL DIFFICILE",'#ffc41a'),S("c1",29.6,32.0,"RETROUVER LA CLÉ PRIVÉE",BL),S("c2",32.1,35.8,"AUCUN ORDINATEUR NE LE TERMINE",R)]
stage('stageD','cd',27.4,35.9,"LE CALCUL",chips,pan(r"""
        drawCalc(pf, t, { bar: 0.05 + 0.3 * ease(seg(t, 29.8, 35.0)), fast: false, mach: "ORDINATEUR ACTUEL", shield: 0 });"""),LIB2)
chips=[NAME("name",36.3,45.3,"LA CRAINTE",'#ff5a5a'),S("c1",37.9,41.5,"UNE MACHINE ASSEZ PUISSANTE",R),S("c2",41.6,45.3,"DES PROTECTIONS PLUS SOLIDES",G)]
stage('stageE','ce',35.9,45.4,"LA CRAINTE",chips,pan(r"""
        var fast = t > 39.9;
        drawCalc(pf, t, { bar: fast ? 0.05 + 0.95 * ease(seg(t, 39.9, 40.9)) : 0.05 + 0.1 * seg(t, 36.0, 39.9), fast: fast, mach: fast ? "MACHINE PUISSANTE" : "ORDINATEUR ACTUEL", shield: ease(seg(t, 43.4, 44.2)) });"""),LIB2)
chips=[S("s1",46.0,50.0,"UN MESSAGE TRANSFORMÉ",BL,290),S("s2",47.0,50.0,"DEUX CLÉS",Y,370),S("s3",47.7,50.0,"UN CALCUL TROP LONG",G,450)]
body=LIGHT+BASE+LIB2+r"""
      var pf = mkCP(5.2, 4.24, PW, PH); pf.m.position.set(0, 0.25, 0); scene.add(pf.m);
      function renderAt(t) {
        if (t < T0 - 0.05 || t > T1 + 0.05) return;
        cam(t, 0, 0, 15.5, 0);
        drawKeys(pf, t, { pub: 1, priv: 1, open: false, msg: 1, locked: true, use: 0 });
        renderer.render(scene, camera);
      }
"""
final_stage(v,'stageF','cf',45.4,54.6,("LE RÉSUMÉ",50.05),("ET TOI ?",50.18),chips,48.7,50.05,(50.05,"Tu fais confiance<br>à ton mot de passe ?"),50.9,51.1,52.1,52.85,body)
st=[('stageA',0,11.7),('stageB',11.7,18.8),('stageC',18.8,27.4),('stageD',27.4,35.9),('stageE',35.9,45.4),('stageF',45.4,54.6)]
make_index('chiffrement',st,54.6,[],[2.0,6.0,9.5,14.5,17.0,20.5,22.9,26.4,30.0,34.0,40.0,43.5,46.5,50.2])
print('ok')
