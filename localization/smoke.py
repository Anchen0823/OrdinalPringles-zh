import http.server, os, pathlib, shutil, subprocess, tempfile, threading
root=pathlib.Path.cwd()
p=root/"__zh_smoke.html"
html=(root/"index.html").read_text(encoding="utf-8")
# Set a visible result only after exercising the actual original game.
probe="""<script>
window.__gameErrors=[];
window.addEventListener('error',e=>{if(e.message)window.__gameErrors.push(e.message)});
window.addEventListener('load',()=>setTimeout(()=>{
  try{
    const before=data.ord.ordinal.toNumber();
    for(let i=0;i<10;i++)document.getElementById('successor').click();
    document.getElementById('maximize').click();
    const after=data.ord.ordinal.toNumber();
    setTimeout(()=>{
      const actual=document.getElementById('ordinal').textContent;
      const button=document.getElementById('successor').textContent;
      const pass=after>before && actual.includes('ω') && button.includes('序数') && !window.__gameErrors.length;
      document.body.setAttribute('data-smoke',pass?'PASS':'FAIL');
      document.body.setAttribute('data-smoke-detail',JSON.stringify({before,after,actual,button,errors:window.__gameErrors}));
    },500);
  }catch(e){document.body.setAttribute('data-smoke','FAIL');document.body.setAttribute('data-smoke-detail',e.message);}
},300));
</script>"""
p.write_text(html.replace("</head>",probe+"</head>"),encoding="utf-8")
class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*args):pass
server=http.server.ThreadingHTTPServer(("127.0.0.1",0),Quiet)
threading.Thread(target=server.serve_forever,daemon=True).start()
browser=shutil.which("google-chrome") or shutil.which("chromium") or shutil.which("chromium-browser")
try:
    assert browser,"Chrome not installed on runner"
    with tempfile.TemporaryDirectory() as profile:
        proc=subprocess.run([browser,"--headless","--no-sandbox","--disable-gpu","--disable-dev-shm-usage","--no-first-run","--disable-background-networking","--user-data-dir="+profile,"--virtual-time-budget=3500","--dump-dom",f"http://127.0.0.1:{server.server_port}/__zh_smoke.html"],capture_output=True,text=True,timeout=75)
        import re
        match=re.search(r'<body[^>]*>',proc.stdout)
        print(match.group(0) if match else proc.stderr[-1500:])
        assert 'data-smoke="PASS"' in proc.stdout,"Real browser smoke test failed"
finally:
    server.shutdown()
    p.unlink(missing_ok=True)
