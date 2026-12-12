import re

with open("www/index.html", "r", encoding="utf-8") as f:
    html = f.read()

new_style = """<style>
* { box-sizing: border-box; -webkit-tap-highlight-color: transparent; }
body {
  margin: 0;
  padding: 36px 14px 24px;
  background: #070707 url('bg.png') center/cover no-repeat fixed;
  color: #f5efe6;
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
  overflow-x: hidden;
  min-height: 100vh;
}
.header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 10px;
  padding: 4px 2px 14px;
}
.brand-logo {
  width: 58px;
  height: 58px;
  border-radius: 50%;
  object-fit: cover;
  border: 1.5px solid #d4af37;
  box-shadow: 0 0 16px rgba(212, 175, 55, 0.35);
  flex-shrink: 0;
  background: #000;
}
.title { flex: 1; }
.title h1 {
  margin: 0;
  font-size: 18px;
  line-height: 1.1;
  letter-spacing: 0.8px;
  font-weight: 800;
  color: #ffffff;
  text-shadow: 0 2px 8px rgba(0,0,0,0.8);
}
.title span {
  display: block;
  margin-top: 4px;
  font-size: 9px;
  letter-spacing: 1.6px;
  color: #b8a98a;
}
.plan-btn {
  flex-shrink: 0;
  background: linear-gradient(180deg, rgba(28,24,18,0.92), rgba(12,10,8,0.95));
  color: #f3d78a;
  border: 1.5px solid #c59b27;
  border-radius: 14px;
  padding: 10px 12px;
  font-size: 12px;
  font-weight: 700;
  box-shadow: 0 0 12px rgba(212,175,55,0.22), inset 0 1px 0 rgba(255,235,170,0.25);
}
.main-box {
  background: transparent;
  border: none;
  padding: 6px 0 10px;
  text-align: center;
}
.mic-ring {
  width: 146px;
  height: 146px;
  margin: 4px auto 14px;
  border-radius: 50%;
  padding: 7px;
  background: radial-gradient(circle, #ffe89e 0%, #c9982c 55%, #6e4e10 100%);
  box-shadow: 0 0 28px rgba(212, 175, 55, 0.45), inset 0 2px 6px rgba(255,255,255,0.5);
  display: flex;
  align-items: center;
  justify-content: center;
}
.mic-ring.listening { animation: pulseGold 1.3s infinite; }
@keyframes pulseGold {
  0% { box-shadow: 0 0 18px rgba(212,175,55,0.45); transform: scale(1); }
  50% { box-shadow: 0 0 38px rgba(255,215,90,0.9); transform: scale(1.03); }
  100% { box-shadow: 0 0 18px rgba(212,175,55,0.45); transform: scale(1); }
}
.mic-btn {
  width: 100%;
  height: 100%;
  border-radius: 50%;
  border: 2px solid #f7dc88;
  background: radial-gradient(circle at 50% 30%, #3d311d 0%, #17130c 72%, #0a0805 100%);
  color: #f6dc8d;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 4px;
  box-shadow: inset 0 3px 10px rgba(255,220,130,0.25);
  }
  .mic-icon-svg {
  width: 34px;
  height: 34px;
  fill: url(#goldGrad);
  filter: drop-shadow(0 2px 4px rgba(0,0,0,0.8));
}
#micLabel {
  font-size: 13px;
  font-weight: 800;
  letter-spacing: 1px;
  color: #f7dc8b;
}
.status-line {
  font-size: 14px;
  font-weight: 700;
  color: #e8c66b;
  margin: 6px 0 12px;
  text-shadow: 0 2px 6px rgba(0,0,0,0.9);
}
.hint-box {
  background: rgba(14, 13, 11, 0.84);
  border: 1.5px solid #9f7a23;
  border-radius: 16px;
  padding: 12px 14px;
  font-size: 12.5px;
  line-height: 1.45;
  color: #e6dfd3;
  margin-bottom: 14px;
  box-shadow: 0 4px 18px rgba(0,0,0,0.65), inset 0 0 12px rgba(212,175,55,0.08);
}
.hint-box b { color: #f3d27a; }
.input-row {
  display: flex;
  gap: 10px;
  margin-bottom: 14px;
}
.input-row input {
  flex: 1;
  background: rgba(14, 13, 11, 0.88);
  border: 1.5px solid #9f7a23;
  border-radius: 14px;
  padding: 13px 14px;
  color: #fff;
  font-size: 14px;
  outline: none;
}
.input-row input::placeholder { color: #9c9282; }
.add-btn {
  width: 48px;
  border-radius: 14px;
  border: 1.5px solid #e7c66b;
  background: linear-gradient(180deg, #f3d57c 0%, #b88724 100%);
  color: #141008;
  font-size: 24px;
  font-weight: 800;
  box-shadow: 0 0 14px rgba(212,175,55,0.3);
}
.tabs {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 7px;
  margin-bottom: 14px;
}
.tab {
  background: rgba(15, 14, 12, 0.88);
  border: 1.5px solid #8f6d1f;
  border-radius: 12px;
  padding: 10px 4px;
  color: #e8dec8;
  font-size: 11px;
  font-weight: 700;
  letter-spacing: 0.3px;
}
.tab.active {
  background: linear-gradient(180deg, #f6da85 0%, #bc8a24 100%);
  color: #141008;
  border-color: #fff0b8;
  box-shadow: 0 0 14px rgba(212,175,55,0.45);
}
.summary-bar {
  background: rgba(15, 14, 12, 0.86);
  border: 1.5px solid #8f6d1f;
  border-radius: 12px;
  padding: 10px 14px;
  margin-bottom: 12px;
  display: flex;
  justify-content: space-between;
  color: #f3d27a;
  font-weight: 700;
  font-size: 13px;
}
.list { display: flex; flex-direction: column; gap: 10px; }
.empty, .empty-state {
  text-align: center;
  color: #a89f91;
  padding: 24px 10px;
  font-size: 14px;
}
.item, .card {
  background: rgba(16, 15, 13, 0.9);
  border: 1.5px solid #8f6d1f;
  border-radius: 14px;
  padding: 12px 14px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 10px;
  color: #f5efe6;
}
.item button, .card button {
  background: rgba(35, 28, 18, 0.9);
  border: 1px solid #b58928;
  color: #f3d27a;
  border-radius: 8px;
  padding: 6px 9px;
}
</style>"""

html = re.sub(r"<style>.*?</style>", new_style, html, count=1, flags=re.DOTALL)

svg_defs = '<svg width="0" height="0" style="position:absolute"><defs><linearGradient id="goldGrad" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" stop-color="#fff1b8"/><stop offset="50%" stop-color="#d4af37"/><stop offset="100%" stop-color="#8a6514"/></linearGradient></defs></svg>'

html = html.replace('<div class="header">', svg_defs + '\n<div class="header">\n  <img src="icon.png" class="brand-logo" alt="VS">', 1)

mic_svg = '<svg class="mic-icon-svg" viewBox="0 0 24 24"><path d="M12 14c1.66 0 3-1.34 3-3V5c0-1.66-1.34-3-3-3S9 3.34 9 5v6c0 1.66 1.34 3 3 3zm5.91-3c-.49 0-.9.36-.98.85C16.52 14.2 14.47 16 12 16s-4.52-1.8-4.93-4.15c-.08-.49-.49-.85-.98-.85-.61 0-1.09.54-1 1.14.49 3 2.89 5.35 5.91 5.78V20c0 .55.45 1 1 1s1-.45 1-1v-2.08c3.02-.43 5.42-2.78 5.91-5.78.1-.6-.39-1.14-1-1.14z"/></svg>'
html = re.sub(r'<span style="font-size:\s*24px;">.*?</span>', mic_svg, html, count=1)

with open("www/index.html", "w", encoding="utf-8") as f:
    f.write(html)
