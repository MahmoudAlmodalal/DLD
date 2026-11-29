#!/usr/bin/env python3
"""Measure A4 page overflow via Chrome DevTools Protocol."""
import json, subprocess, time, sys, urllib.request, os, signal
import websocket

CHROME = "google-chrome"
PORT = 9333
PROFILE = "/tmp/opencode/chrome-qa"

JS = r"""
(() => {
  const out = [];
  document.querySelectorAll('.a4-page').forEach((pg, i) => {
    const body = pg.querySelector('.page-body');
    const pr = pg.getBoundingClientRect();
    const br = body ? body.getBoundingClientRect() : null;
    let maxBottom = 0, worst = '';
    if (body) {
      const limit = br.bottom;
      body.querySelectorAll(':scope > *').forEach(ch => {
        const r = ch.getBoundingClientRect();
        if (r.bottom > maxBottom) { maxBottom = r.bottom; worst = (ch.className || ch.tagName) + ''; }
      });
    }
    out.push({
      page: i + 1,
      id: pg.id,
      pageH: Math.round(pr.height),
      bodyH: br ? Math.round(br.height) : 0,
      scrollH: body ? body.scrollHeight : 0,
      clientH: body ? body.clientHeight : 0,
      over: body ? Math.max(0, body.scrollHeight - body.clientHeight) : 0,
      content: body ? Array.from(body.children).reduce((a,c)=>a+c.getBoundingClientRect().height,0) : 0,
      maxBottom: Math.round(maxBottom),
      limit: br ? Math.round(br.bottom) : 0,
      worst: worst
    });
  });
  return JSON.stringify(out);
})()
"""


def main(path):
    subprocess.run(["pkill", "-f", "remote-debugging-port=%d" % PORT], capture_output=True)
    time.sleep(0.5)
    proc = subprocess.Popen([CHROME, "--headless=new", "--disable-gpu", "--no-sandbox",
                             "--remote-debugging-port=%d" % PORT, "--remote-allow-origins=*", "--disable-extensions", "--no-first-run",
                             "--user-data-dir=" + PROFILE, "about:blank"],
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
    ws = None
    for _ in range(40):
        try:
            data = json.load(urllib.request.urlopen("http://127.0.0.1:%d/json" % PORT))
            tabs = [t for t in data if t.get("type") == "page"]
            if tabs:
                ws = websocket.create_connection(tabs[0]["webSocketDebuggerUrl"], timeout=30, suppress_origin=True)
                break
        except Exception:
            time.sleep(0.25)
    if not ws:
        print("cannot connect"); proc.kill(); return 1
    mid = 0
    def cmd(method, params=None):
        nonlocal mid
        mid += 1
        ws.send(json.dumps({"id": mid, "method": method, "params": params or {}}))
        while True:
            m = json.loads(ws.recv())
            if m.get("id") == mid:
                return m

    cmd("Page.enable")
    cmd("Emulation.setEmulatedMedia", {"media": "print"})
    cmd("Page.navigate", {"url": "file://" + os.path.abspath(path)})
    time.sleep(2.5)
    cmd("Runtime.evaluate", {"expression": "document.fonts.ready.then(()=>1)", "awaitPromise": True})
    time.sleep(0.5)
    r = cmd("Runtime.evaluate", {"expression": JS, "returnByValue": True})
    val = r["result"]["result"].get("value", "[]")
    rows = json.loads(val)
    bad = 0
    for x in rows:
        flag = "OVER" if x["over"] > 1 or x["maxBottom"] > x["limit"] + 1 else "ok"
        if flag != "ok":
            bad += 1
        fill = 100.0 * x["content"] / x["clientH"] if x["clientH"] else 0
        print("%2d %-4s fill=%3.0f%% content=%4d/%4d over=%3d %s" %
              (x["page"], flag, fill, x["content"], x["clientH"], x["over"], x["worst"][:34]))
    print("PAGES:", len(rows), "OVERFLOW:", bad)
    ws.close(); proc.terminate()
    try: proc.wait(timeout=3)
    except Exception: proc.kill()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
