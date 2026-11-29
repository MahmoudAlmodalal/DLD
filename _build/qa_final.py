#!/usr/bin/env python3
"""Functional + print QA for one generated lecture via Chrome CDP + PyMuPDF."""
import json, subprocess, time, sys, os, urllib.request
import websocket
import fitz

CHROME = "google-chrome"
PORT = 9344
PROFILE = "/tmp/opencode/chrome-qa-final"


def evaluate(ws, expr, awaitp=False):
    ws.send(json.dumps({"id": next(counter), "method": "Runtime.evaluate",
                        "params": {"expression": expr, "returnByValue": True,
                                   "awaitPromise": awaitp}}))
    while True:
        m = json.loads(ws.recv())
        if m.get("id") == counter_value():
            if "exceptionDetails" in m.get("result", {}):
                raise RuntimeError(str(m["result"]["exceptionDetails"]))
            return m["result"]["result"].get("value")


class C:
    def __init__(self):
        self.i = 0

    def __call__(self):
        self.i += 1
        return self.i

    def value(self):
        return self.i


counter = C()


def next(counter):
    return counter()


def counter_value():
    return counter.value()


def cmd(ws, method, params=None):
    ws.send(json.dumps({"id": next(counter), "method": method, "params": params or {}}))
    while True:
        m = json.loads(ws.recv())
        if m.get("id") == counter.value():
            return m


def main(path):
    path = os.path.abspath(path)
    subprocess.run(["pkill", "-f", "remote-debugging-port=%d" % PORT], capture_output=True)
    time.sleep(0.4)
    proc = subprocess.Popen([CHROME, "--headless=new", "--disable-gpu", "--no-sandbox",
                             "--remote-allow-origins=*", "--disable-extensions",
                             "--no-first-run", "--remote-debugging-port=%d" % PORT,
                             "--user-data-dir=" + PROFILE, "about:blank"],
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                            start_new_session=True)
    ws = None
    for _ in range(50):
        try:
            data = json.load(urllib.request.urlopen("http://127.0.0.1:%d/json" % PORT))
            tabs = [t for t in data if t.get("type") == "page"]
            if tabs:
                ws = websocket.create_connection(tabs[0]["webSocketDebuggerUrl"],
                                                 timeout=40, suppress_origin=True)
                break
        except Exception:
            time.sleep(0.2)
    if not ws:
        print("CDP FAILED"); proc.kill(); return 1

    cmd(ws, "Page.enable")
    cmd(ws, "Runtime.enable")
    cmd(ws, "Page.addScriptToEvaluateOnNewDocument", {
        "source": "window.__errs=[];window.addEventListener('error',e=>window.__errs.push((e.error&&e.error.stack)||String(e.message)));"})
    cmd(ws, "Page.navigate", {"url": "file://" + path})
    time.sleep(2.0)
    evaluate(ws, "document.fonts.ready.then(()=>1)", True)

    print("== FUNCTIONAL ==")
    checks = [
        ("pages", "document.querySelectorAll('.a4-page').length"),
        ("questions", "typeof QUIZ!=='undefined' ? QUIZ.length : -1"),
        ("printButtons", "!!document.getElementById('printStudent')&&!!document.getElementById('printKey')"),
        ("navButtons", "document.querySelectorAll('.nav-btn').length"),
        ("labs", "!!document.getElementById('openLab')&&!!document.getElementById('labModal')"),
        ("jsErrors", "window.__errs.length ? window.__errs.join('|') : 'none'"),
    ]
    results = {}
    for name, expr in checks:
        results[name] = evaluate(ws, expr)
        print("  %-14s %s" % (name, results[name]))

    # quiz grading: answer Q1 correctly
    setup = """(()=>{
      const q=QUIZ[0];
      if(q.cat==='MCQ'){
        const r=document.querySelector('#q1 input[value="'+q.answer+'"]'); if(r) r.checked=true;
      } else if(q.cat==='TF'){
        const r=document.querySelector('#q1 input[value="'+(q.answer?'T':'F')+'"]'); if(r) r.checked=true;
        const j=document.querySelector('#q1 .just'); if(j) j.value='لأن القاعدة تنص على ذلك بوضوح';
      } else {
        const i=document.querySelector('#q1 .ans-input'); if(i) i.value=String(q.answers? q.answers[0] : (q.fields?q.fields[0].answers[0]:''));
      }
      document.getElementById('checkBtn').click();
      return document.getElementById('scoreBox').textContent;
    })()"""
    print("  grading      ", evaluate(ws, setup))
    print("  keyToggle    ", evaluate(ws,
        "document.getElementById('toggleKeys').click();document.body.classList.contains('show-keys')"))
    print("  labRun       ", evaluate(ws, """(()=>{
        document.getElementById('openLab').click();
        document.getElementById('labRun').click();
        const t=document.getElementById('labOut').textContent.trim();
        const ok=t.length>8 && !t.startsWith('ERROR');
        document.getElementById('labClose').click();
        return ok ? ('ok: '+t.slice(0,60).replace(/\\n/g,' / ')) : ('BAD: '+t.slice(0,80));
      })()"""))
    print("  printModes   ", evaluate(ws, """(()=>{
        window.print=()=>{window.__printed=true};
        document.getElementById('printStudent').click();
        const s=!document.body.classList.contains('show-keys');
        document.getElementById('printKey').click();
        const k=document.body.classList.contains('show-keys');
        document.body.classList.remove('show-keys');
        return 'student='+s+' key='+k;
      })()"""))

    print("== PRINT ==")
    for mode, keys in (("student", False), ("key", True)):
        evaluate(ws, "document.body.classList.%s('show-keys')" % ("add" if keys else "remove"))
        time.sleep(0.3)
        r = cmd(ws, "Page.printToPDF", {"printBackground": True, "preferCSSPageSize": True})
        data = r.get("result", {}).get("data")
        if not data:
            print("  %s PRINT FAILED" % mode); continue
        import base64
        pdf = base64.b64decode(data)
        out = "/tmp/opencode/dld/%s_%s.pdf" % (os.path.basename(path).replace(".html", ""), mode)
        open(out, "wb").write(pdf)
        d = fitz.open(out)
        tiny = []
        for i, pg in enumerate(d):
            n = len(pg.get_text().strip())
            if n < 180:
                tiny.append((i + 1, n))
        sizes = {(round(pg.rect.width), round(pg.rect.height)) for pg in d}
        print("  %-8s pages=%d size=%s tiny=%s" % (mode, d.page_count, sizes, tiny))
        # sample branding check
        alltxt = "".join(pg.get_text() for pg in d)
        print("           branding=%s solutionsText=%s" %
              ("MET" in alltxt, alltxt.count("نموذج الإجابة:")))
    ws.close()
    proc.terminate()
    try: proc.wait(timeout=3)
    except Exception: proc.kill()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
