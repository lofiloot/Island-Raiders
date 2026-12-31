"""Run with a local server on port 8787, Python Playwright and Chromium."""
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(executable_path='/usr/bin/chromium')
    page = browser.new_page(viewport=dict(width=844, height=390), has_touch=True)
    errors = []
    page.on('pageerror', lambda error: errors.append(str(error)))
    page.goto('http://127.0.0.1:8787/')
    page.set_default_timeout(3500)
    page.get_by_text('Human', exact=False).first.tap()
    page.keyboard.down('d')
    page.wait_for_function('x > 400')
    page.keyboard.up('d')
    page.evaluate('x=1615')
    page.tap('#act')
    page.get_by_text('Enter portal').tap()
    page.tap('#orders')
    page.get_by_text('Hold', exact=True).tap()
    for w,h in [(375,750),(1024,768),(1366,768),(844,390)]:
        page.set_viewport_size(dict(width=w,height=h))
        page.tap('#form')
        assert page.evaluate('game.order===1 && act.getBoundingClientRect().right<=innerWidth')
    page.tap('#act')
    page.get_by_text('Retreat', exact=True).last.tap()
    assert page.evaluate('s.budget===100 && !game')
    page.evaluate("""()=>{
      muted=true
      for(let r of Object.keys(races)){
        start(r);battle(false);draw()
        for(let i=0;i<2600&&game;i++){x=Math.max(x,game.front-115);step(.04)}
        if(game||s.gold<=0||s.budget!==120)throw Error(r)
      }
      battle(false);hp=0;step(.04)
      if(s.budget!==96)throw Error('loss')
      start('Human');s.gold=400;design()
    }""")
    page.get_by_text('Archer tower', exact=False).first.tap()
    page.wait_for_function('act.disabled && s.gold===400')
    page.touchscreen.tap(653,195)
    page.wait_for_function('!act.disabled')
    page.tap('#act')
    page.evaluate('s.job.left=.05')
    page.wait_for_function('s.walls.length===1')
    page.reload()
    assert page.evaluate("s.gold===348 && s.walls[0]==='Archer tower'")
    print(page.evaluate("""()=>{
      if(Math.abs(site('Archer tower').x-678)>5)throw Error('tower placement')
      preview('Infantry',0,site('Infantry'));x=550;place()
      if(s.gold!==348||site('Infantry').x!==550)throw Error('move')
      for(let result of ['Victory','Defeat','Retreat']){
        let initialState=JSON.stringify(s.layout)
        battle(true)
        for(let b of s.layout){
          let a=game.actors.find(u=>u.d===1&&u.k===b.k&&u.x===b.x)
          if(!a||a.hp!==a.max)throw Error('layout mismatch')
          damage(a,99999)
        }
        draw();finish(result)
        if(JSON.stringify(s.layout)!==initialState)throw Error('damage persisted')
      }
      muted=true;s.seats=1;s.inbound=true;battle(true)
      if(!game.actors.some(a=>a.tower))throw Error('no tower crew')
      for(let i=0;i<3000&&game;i++)step(.04)
      if(game||s.gold!==348)throw Error('defence')
      let outcomes=[]
      for(let i=0;i<12;i++){
        start('Human');s.round=i;s.budget=340;s.gold=1200
        for(let k of siege)buy(s,k)
        battle(false);draw()
        for(let j=0;j<3000&&game;j++){x=Math.max(55,Math.max(...game.actors.filter(a=>a.d===1&&a.hp>0).map(a=>a.x))-140);step(.04)}
        if(game)throw Error('stalled '+i+' '+game.actors.filter(a=>a.hp>0).map(a=>a.k+Math.round(a.x)))
        if(!s.wins)throw Error('siege failed '+i)
        outcomes.push(box.querySelector('h1').textContent)
      }
      return outcomes
    }"""))
    assert not errors, errors[:3]
    browser.close()
