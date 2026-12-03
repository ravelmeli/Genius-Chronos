import sys
sys.path.insert(0,'/tmp/claude-0/gen')
from lib_common import *
JSC=r"""
      var PW = 760, PH = 620;
      function arrow(c, x1, y1, x2, y2, col, lw) { var a = Math.atan2(y2 - y1, x2 - x1); c.strokeStyle = col; c.fillStyle = col; c.lineWidth = lw || 10; c.beginPath(); c.moveTo(x1, y1); c.lineTo(x2 - 18 * Math.cos(a), y2 - 18 * Math.sin(a)); c.stroke(); c.beginPath(); c.moveTo(x2, y2); c.lineTo(x2 - 34 * Math.cos(a - 0.45), y2 - 34 * Math.sin(a - 0.45)); c.lineTo(x2 - 34 * Math.cos(a + 0.45), y2 - 34 * Math.sin(a + 0.45)); c.closePath(); c.fill(); }
      function txt(c, s, x, y, col, size, al) { c.fillStyle = col; c.font = "700 " + (size || 30) + "px monospace"; c.textAlign = al || "left"; c.fillText(s, x, y); c.textAlign = "left"; }
      function base(c) { c.clearRect(0, 0, PW, PH); c.fillStyle = "#0b1426"; rr(c, 4, 4, PW - 8, PH - 8, 30); c.fill(); c.strokeStyle = "#2c4577"; c.lineWidth = 5; c.stroke(); }
      function pop(m, a) { m.visible = a > 0.01; m.scale.setScalar(Math.max(0.01, a)); }
      function A(c, a) { c.globalAlpha = Math.max(0, Math.min(1, a)); }
      function R1(c) { c.globalAlpha = 1; }
"""
NAME=lambda n,a,b,t,col:(n,a,b,t,'neon',290,col)
S=lambda n,a,b,t,col,top=370:(n,a,b,t,'s',top,col)
def pan(drawcall, y=0.0):
    return r"""
      var pf = mkCP(5.2, 4.24, PW, PH); pf.m.position.set(0, %s, 0); scene.add(pf.m);
      function renderAt(t) {
        if (t < T0 - 0.05 || t > T1 + 0.05) return;
        cam(t, 0, 0, 15.5, 0);
%s
        renderer.render(scene, camera);
      }
"""%(y,drawcall)
def body_final(draw, y=0.2):
    return LIGHT+BASE+JS_LIB_PLACEHOLDER if False else None
