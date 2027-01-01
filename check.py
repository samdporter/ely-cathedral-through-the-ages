from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium')
 page=b.new_page()
 page.on("pageerror",lambda error:print(error))
 for w,h,n,f in [(1600,900,0,1),(1440,880,8,0),(390,844,12,0),(1600,900,1,1)]:
  page.set_viewport_size(dict(width=w,height=h))
  page.set_content(Path('index.html').read_text().replace('location.search',repr(f'?step={n}'+('&film=1' if f else ''))))
  page.wait_for_timeout(400)
  page.screenshot(path=f'/tmp/v{n}.png',full_page=True)
  print(page.title(),page.locator('h1').inner_text(),page.evaluate('[document.body.scrollWidth,document.body.scrollHeight]'))
  if not f:
   page.click('#next');assert page.locator('#jump').input_value()==str(n+1)
   page.click('#notes');page.keyboard.press('Escape');page.click('#drawing');page.keyboard.press('Escape')
   page.click('#play');page.click('#play')
 b.close()
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium')
 page=b.new_page()
 page.route('https://ely.example/**',lambda route:route.fulfill(content_type='text/html',body=Path(route.request.url.split('/')[-1]).read_bytes()))
 page.goto('https://ely.example/embed.html')
 viewer=page.frame_locator('iframe')
 viewer.locator('#next').click()
 assert viewer.locator('h1').inner_text()=='A Norman beginning'
 viewer.locator('#jump').select_option('20')
 viewer.locator('#notes').click()
 assert viewer.locator('dialog a').count()==12
 page.keyboard.press('Escape')
 viewer.locator('#play').click()
 assert viewer.locator('#jump').input_value()=='0'
 viewer.locator('#play').click()
 print('Embedded navigation, sources and restart passed')
 b.close()
