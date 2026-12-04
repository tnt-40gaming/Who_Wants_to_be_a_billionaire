/* Responsive layout only: reuse actual original nodes, event handlers and styles. */
window.installOriginalLandscape=function(page, buildLadder){
 const body=document.body, nav=body.querySelector('.gamebar'), main=body.querySelector('main');
 if(!nav||!main)return;
 const native=location.hostname==='appassets.androidplatform.net';
 const phone=()=>native||((matchMedia('(pointer: coarse)').matches||navigator.maxTouchPoints>0||/Android|iPhone|iPod/i.test(navigator.userAgent))&&Math.min(screen.width,screen.height)<=650);
 const rail=document.createElement('div'),drawer=document.createElement('aside');
 rail.className='original-mobile-rail'; drawer.className='original-mobile-drawer';drawer.id='original-mobile-drawer';rail.hidden=drawer.hidden=true;
 const title=document.createElement('div');title.className='original-drawer-title';const content=document.createElement('div');content.className='original-drawer-content';drawer.append(title,content);
 const entries={}, originalPlaces=new Map();let open='',active=false;
 const move=(el,dest)=>{if(!el)return;if(!originalPlaces.has(el)){let placeholder=document.createComment('original position');el.before(placeholder);originalPlaces.set(el,placeholder)}dest.append(el)};
 const restore=el=>{const marker=originalPlaces.get(el);if(marker){marker.after(el);marker.remove();originalPlaces.delete(el)}};
 const life=body.querySelector('#lifeline-group');const ladder=body.querySelector('#ladder-tier-11')?.parentElement?.parentElement;
 const core=life?.parentElement?.parentElement;const stage=core?.parentElement;const control=life?.parentElement;const status=main.querySelector('section');
 if(core){core.classList.add('original-hot-core');stage.classList.add('original-stage');control.classList.add('original-hot-controls');core.children[1]?.classList.add('original-question');body.querySelector('#lock-in-btn')?.parentElement?.classList.add('original-lock-bar');status?.classList.add('original-status');stage.children[1]?.classList.add('original-side');}
 const fallback=document.createElement('div');fallback.className='original-ladder-copy';buildLadder(fallback);
 function close(){if(!open)return;open='';drawer.hidden=true;body.classList.remove('original-flyout-open');Object.values(entries).forEach(b=>b.setAttribute('aria-expanded','false'));content.querySelectorAll(':scope > *').forEach(e=>e.hidden=true)}
 function toggle(key){if(!active||body.classList.contains('music-locked')||body.querySelector('.game-modal'))return;if(open===key){close();return}close();open=key;title.textContent=({menu:'Menu',life:'Lifelines',ladder:'Money Ladder'})[key];const panel=key==='menu'?nav:key==='life'?life:ladder||fallback;panel.hidden=false;drawer.hidden=false;body.classList.add('original-flyout-open');entries[key].setAttribute('aria-expanded','true');}
 function add(key,label){const b=document.createElement('button');b.type='button';b.textContent=label;b.setAttribute('aria-controls',drawer.id);b.setAttribute('aria-expanded','false');b.onclick=()=>toggle(key);entries[key]=b;rail.append(b)}
 add('menu','Menu');if(page==='play'&&life)add('life','Lifelines');add('ladder','Money Ladder');
 const rotate=document.createElement('div');rotate.className='original-rotate-notice';rotate.textContent='Rotate your phone to landscape to play.';rotate.hidden=true;
 body.append(rail,drawer,rotate);
 function sync(){const next=phone();if(next!==active){active=next;body.classList.toggle('original-phone',active);if(active){move(nav,content);if(life)move(life,content);if(ladder)move(ladder,content);else content.append(fallback);[...content.children].forEach(e=>e.hidden=true);rail.hidden=false;}else{close();for(const el of [...originalPlaces.keys()]){el.hidden=false;restore(el)}fallback.remove();rail.hidden=true;drawer.hidden=true;}}
 rotate.hidden=!active||innerWidth>=innerHeight;}
 sync();
 // Keep the original icon font when available; use compact symbols only if the remote font cannot load.
 const glyphs={monetization_on:'◉',payments:'$',person:'●',volume_up:'♪',volume_off:'♫',adjust:'◎',verified_user:'✓',timer:'◷',exit_to_app:'↪',groups:'♟',psychology:'✦',call:'☎',sync:'↻',lock:'▣',live_tv:'▣',star:'★',equalizer:'▥',menu:'☰',emoji_events:'★',leaderboard:'▥',arrow_forward:'→',play_arrow:'▶',bolt:'ϟ'};
 function iconFallback(){if(!document.body.classList.contains('original-phone'))return;body.classList.add('original-icons-fallback');const mark=()=>body.querySelectorAll('.material-symbols-outlined').forEach(e=>{let icon=glyphs[e.textContent.trim()]||'◆';if(e.dataset.fallbackIcon!==icon)e.dataset.fallbackIcon=icon});mark();new MutationObserver(mark).observe(body,{childList:true,subtree:true,characterData:true});}
 if(document.fonts){document.fonts.load('16px "Material Symbols Outlined"').then(f=>{if(!f.length)iconFallback()}).catch(iconFallback)}else iconFallback();
 window.addEventListener('resize',sync);matchMedia('(pointer: coarse)').addEventListener?.('change',sync);
 // Actual lifeline buttons retain game.js handlers; collapse the drawer after using one.
 life?.addEventListener('click',e=>{if(active&&e.target.closest('button:not(:disabled)'))queueMicrotask(close)},true);
 window.closeOriginalFlyout=()=>{if(open){close();return true}return false};
};
