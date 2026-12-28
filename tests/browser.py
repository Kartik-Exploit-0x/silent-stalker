# SPDX-FileCopyrightText: 2025-2026 Kartikey Verma
# SPDX-License-Identifier: GPL-3.0-only
from playwright.sync_api import sync_playwright
from http.server import SimpleHTTPRequestHandler,ThreadingHTTPServer
from threading import Thread
from pathlib import Path
import subprocess
class Handler(SimpleHTTPRequestHandler):
 def log_message(self,*args):pass
server=ThreadingHTTPServer(('127.0.0.1',0),Handler)
Thread(target=server.serve_forever,daemon=True).start()
url='http://127.0.0.1:'+str(server.server_port)
out=Path('.work');out.mkdir(exist_ok=True)
with sync_playwright() as pw:
 browser=pw.chromium.launch(channel='chrome',args=['--enable-unsafe-swiftshader'])
 page=browser.new_page(viewport={'width':1440,'height':940},reduced_motion='reduce')
 errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.goto(url+'/website/review-dist/')
 page.wait_for_selector('canvas',timeout=15000)
 page.wait_for_timeout(2200)
 page.screenshot(path='.work/desktop.png')
 print('downloads',len(page.locator('a[download]').all()))
 for a in page.locator('a[download]').all():
  res=page.request.get(a.evaluate('a=>a.href'))
  assert res.ok and len(res.body())>0
 for label in ['Explode','Assemble','Top','Bottom','Wireframe','Transparent PCB','Labels','Isolate','Reset','Light']:
  page.get_by_role('button',name=label,exact=True).click(timeout=6000)
 page.locator('select').select_option('MPU-1')
 assert 'MPU-6050' in page.locator('.readout').inner_text()
 page.set_viewport_size({'width':390,'height':844})
 page.wait_for_timeout(900)
 page.screenshot(path='.work/mobile.png')
 assert page.evaluate('document.body.scrollWidth')<=390
 print('errors',errors);assert not errors
 page.set_viewport_size({'width':1200,'height':1000})
 html=subprocess.check_output(['node','--input-type=module','-e',"import {marked} from 'marked';import fs from 'node:fs';console.log(marked.parse(fs.readFileSync('../README.md','utf8')))"],cwd='website')
 Path('.work/readme.html').write_bytes(b'<meta charset=utf-8><base href="/"><style>body{max-width:950px;margin:auto;font:16px/1.55 Arial;color:#152234}img{max-width:100%}td,th{padding:10px;border:1px solid #ddd}table{border-collapse:collapse}a{color:#067389}</style>'+html)
 page.goto(url+'/.work/readme.html',wait_until='domcontentloaded')
 page.wait_for_timeout(1700)
 print('bad images',page.locator('img').evaluate_all('els=>els.filter(e=>!e.naturalWidth).map(e=>e.src)'))
 page.screenshot(path='.work/readme.png',full_page=True,timeout=20000)
 browser.close()
server.shutdown()
