{
const $=id=>document.getElementById(id);
const reels={film:{src:'showreel.mp4',poster:'poster.jpg'},gry:{src:'reel-gry.mp4',poster:'poster-gry.jpg'}};
const film=[
 {t:0,name:'AeroSonic',kind:['Reklama · rescore · 30 s','Ad · rescore · 30 s'],img:'aerosonic.jpg',txt:['Muzyka do spotu słuchawek: bit w tempie biegu, deszcz i neony, napięcie przed skokiem w slow motion. Na logo bit się urywa i zostają czyste dzwonki.','Music for a headphone spot: a beat at running pace, rain and neon, tension before the slow-motion jump. On the logo the beat cuts out and only clean bells remain.']},
 {t:19.1,name:'Lśnienie / The Shining',kind:['Horror · rescore · scena z korytarza','Horror · rescore · corridor scene'],img:'cue-lsnienie.jpg',txt:['Napięcie budowane od ciszy: niski dron, dzwonki, szkło i oddechy, z metaliczną kalimbą przy bliźniaczkach i ostrymi uderzeniami w przebitkach.','Tension built from silence: low drone, bells, glass and breath, with a metallic kalimba for the twins and harsh hits on the flash cuts.']},
 {t:38.6,name:'Harry Potter',kind:['Akcja / fantasy · rescore · bitwa','Action / fantasy · rescore · battle'],img:'cue-hp.jpg',txt:['Pojedynek w hybrydowym, elektronicznym brzmieniu: garage’owy bit, pocięty wokal, chóry i mocne uderzenie na cięcie mieczem.','A duel scored with a hybrid electronic sound: garage beat, chopped vocal, choirs and a heavy impact on the sword strike.']},
 {t:59.4,name:'GHOST CHOP',kind:['Własny instrument · sound design','Own instrument · sound design'],img:'ghostchop.jpg',top:true,txt:['Sampler do nocnego UK garage, który zaprojektowałem: cięcie wokali, sekwencer, synteza granularna, resampling, taśmowe chwianie i ciemny pogłos.','A night-time UK garage sampler I designed: vocal chops, sequencer, granular synthesis, resampling, tape wobble and dark reverb.']}
];
const gry=[
 {t:4,name:'Silent Hill 2 (remake)',kind:['Gra · sound redesign · 60 s','Game · sound redesign · 60 s'],img:'sh2.jpg',txt:['Całe audio fragmentu rozgrywki zrobione od zera: kroki i foley, ambient mgły, dźwięki przedmiotów i interfejsu.','All audio for a gameplay clip rebuilt from scratch: footsteps and foley, fog ambience, item and UI sounds.']}
];
const fmt=s=>{s=Math.floor(s);return String(Math.floor(s/60)).padStart(2,'0')+':'+String(s%60).padStart(2,'0')};
const L=a=>`<span class="pl">${a[0]}</span><span class="en">${a[1]}</span>`;
const cueHtml=(list,reel)=>list.map(c=>`<div class="cue"><div class="tc">${fmt(c.t)}</div><div class="thumb">${c.img?`<img src="${c.img}" alt="${c.name}" loading="lazy" style="object-position:${c.top?'center 20%':'center'}">`:''}</div><div><h3>${c.name}</h3><div class="kind">${L(c.kind)}</div><p>${L(c.txt)}</p></div><div class="go"><button class="btn" type="button" data-reel="${reel}" data-t="${c.t}">${L(['Zobacz w showreelu','Watch in reel'])}</button></div></div>`).join('');
if($('cues-film'))$('cues-film').innerHTML=cueHtml(film.slice(0,3),'film');
if($('cues-gry'))$('cues-gry').innerHTML=cueHtml(gry,'gry');

const v=$('v');let cur='film';if(v){
const chips=()=>{const list=cur==='film'?film:gry;$('chips').innerHTML=list.map(c=>`<button class="chip" type="button" data-reel="${cur}" data-t="${c.t}"><b>${fmt(c.t)}</b>${c.name}</button>`).join('')};
const setReel=(r,t,play)=>{
 if(r!==cur){cur=r;v.pause();v.poster=reels[r].poster;v.src=reels[r].src;v.load();chips();}
 $('t-film').setAttribute('aria-selected',r==='film');$('t-gry').setAttribute('aria-selected',r==='gry');
 if(t!=null){const go=()=>{try{v.currentTime=t}catch(e){} if(play){const p=v.play();if(p)p.catch(()=>{})}};if(v.readyState>=1)go();else v.addEventListener('loadedmetadata',go,{once:true});}
};
chips();
$('t-film').addEventListener('click',()=>setReel('film'));
$('t-gry').addEventListener('click',()=>setReel('gry'));
if($('watch'))$('watch').addEventListener('click',()=>{setReel(cur,0,true);v.scrollIntoView({behavior:'smooth',block:'center'})});
document.addEventListener('click',e=>{const b=e.target.closest('[data-t]');if(!b)return;setReel(b.dataset.reel,+b.dataset.t,true);$('reel').scrollIntoView({behavior:'smooth',block:'start'});});
}

const PLAY='<svg viewBox="0 0 24 24"><path d="M7 4l13 8-13 8z"/></svg>',PAUSE='<svg viewBox="0 0 24 24"><path d="M6 4h4v16H6zM14 4h4v16h-4z"/></svg>';
const assets=[
 {f:'g-mus-surreal-theme.mp3',n:'MUS_Surreal_Theme',d:['Motyw muzyczny','Music theme'],l:'0:10'},
 {f:'g-amb-brain-hum.mp3',n:'AMB_Brain_Hum',d:['Ambient: szum wnętrza mózgu','Ambience: inside the brain'],l:'0:06'},
 {f:'g-amb-thought-echo.mp3',n:'AMB_Thought_Echo',d:['Ambient: echo myśli','Ambience: echoing thoughts'],l:'0:07'},
 {f:'g-sfx-fear-build-up.mp3',n:'SFX_Fear_Build_Up',d:['Narastający lęk','Building dread'],l:'0:07'},
 {f:'g-sfx-heart-beat-echo.mp3',n:'SFX_Heart_Beat_Echo',d:['Bicie serca z echem','Echoing heartbeat'],l:'0:05'},
 {f:'g-sfx-inner-whisper.mp3',n:'SFX_Inner_Whisper',d:['Wewnętrzny szept','Inner whisper'],l:'0:08'},
 {f:'g-sfx-thought-silence.mp3',n:'SFX_Thought_Silence',d:['Cisza myśli','Silence of thoughts'],l:'0:18'}
];
const tracks=[
 {f:'all-before.mp3',n:'All Before (ReMaster 2025)',d:['Bexx & Snik','Bexx & Snik'],l:'2025'},
 {f:'never-come-back.mp3',n:'Never Come Back',d:['Bexx & Snik · drum and bass','Bexx & Snik · drum and bass'],l:'2025'},
 {f:'you-moved-me.mp3',n:'You Moved Me',d:['Bexx','Bexx'],l:'2025'},
 {f:'swag.mp3',n:'SWAG',d:['Snik & Bexx','Snik & Bexx'],l:'2022'}
];
const presets=[
 {f:'gc-night-bus.mp3',n:'NIGHT BUS',d:['2-step, 138 BPM','2-step, 138 BPM']},
 {f:'gc-sodium.mp3',n:'SODIUM',d:['wokal daleko, długie ogony, deszcz','distant vocal, long tails, rain']},
 {f:'gc-last-train.mp3',n:'LAST TRAIN',d:['half time, ciemne akordy','half time, dark chords']},
 {f:'gc-pirate-fm.mp3',n:'PIRATE FM',d:['gęsty UKG, trzaski','busy UKG, crackle']},
 {f:'gc-underpass-170.mp3',n:'UNDERPASS 170',d:['break podbity do jungle','break pitched into jungle']},
 {f:'gc-wet-concrete.mp3',n:'WET CONCRETE',d:['bez bębnów, ambient','no drums, ambient']},
 {f:'gc-2am-choir.mp3',n:'2AM CHOIR',d:['duch na obu ścieżkach, kwarta','ghost on both tracks, a fourth apart']},
 {f:'gc-init.mp3',n:'INIT',d:['czysto, pod własne nagrania','clean, for your own takes']},
 {f:'gc-dubplate.mp3',n:'DUBPLATE 140',d:['half time, akordy z duckingiem','half time, ducked chords']},
 {f:'gc-speed-garage.mp3',n:'SPEED GARAGE',d:['pompujący break','pumping break']},
 {f:'gc-deep-2step.mp3',n:'DEEP 2-STEP',d:['leniwy swing, przestrzeń','lazy swing, space']},
 {f:'gc-roller.mp3',n:'ROLLER',d:['ósemki z ratchetami','eighths rolling into ratchets']},
 {f:'gc-rave-92.mp3',n:'RAVE 92',d:['hardcore\'owy break i molowe stabsy','hardcore break and minor stabs']},
 {f:'gc-hoover-dive.mp3',n:'HOOVER DIVE',d:['break i opadające hoovery','a break under diving hoovers']},
 {f:'gc-warehouse.mp3',n:'WAREHOUSE',d:['stabsy na offbeatach','stabs on the off-beats']},
 {f:'gc-nokta.mp3',n:'NOKTA',d:['nowość w 0.5 · 132 BPM, f-moll, filtr oddycha co dwa takty','new in 0.5 · 132 BPM, F minor, the filter breathing every two bars']},
 {f:'gc-grains.mp3',n:'GRAINS',d:['nowość w 0.5 · ziarna na wokalu, potem rozciągnięte w pad','new in 0.5 · grains on the vocal, then stretched into a pad']}
];
const feat=[
 [['Dwie ścieżki','Two tracks'],['breaki, „duch” wokalu, akordy, rave stabsy i hoovery, cięte na 8 lub 16 kawałków','breaks, a ghost vocal, chords, rave stabs and hoovers, cut into 8 or 16 slices']],
 [['Sekwencer 16 kroków','16-step sequencer'],['strojenie, akcent, prawdopodobieństwo i ratchety, synchronizacja z DAW','tune, accent, probability and ratchets, synced to the DAW']],
 [['Nagrywanie na żywo','Live sampling'],['nagrywa wejście dokładnie przez 2 takty i od razu je tnie','records the input for exactly two bars and chops it on the grid']],
 [['Filtry z LFO w tempie','Tempo-synced filters'],['osobny filtr na każdą ścieżkę, LFO od 1/4 do 4 taktów','a filter on each track, LFO from 1/4 to 4 bars']],
 [['Synteza granularna','Granular synthesis'],['kawałek próbki zamienia się w chmurę ziaren: pady, chóry, zamrożone tekstury','a slice becomes a cloud of grains: pads, choirs, frozen textures']],
 [['Resampling','Resampling'],['nagrywa własne wyjście z efektami i tnie je od nowa','records its own output with the effects and chops it again']],
 [['Brud i przestrzeń','Grit and space'],['chwianie taśmy, rozmycie, trzaski winylu, deszcz, ducking i ciemny pogłos','tape wobble, blur, vinyl crackle, rain, ducking and a dark reverb']],
 [['16 presetów','16 presets'],['plus 8 slotów użytkownika i łańcuch patternów','plus 8 user slots and a pattern chain']]
];
if($('feat'))$('feat').innerHTML=feat.map(f=>`<li><b>${L(f[0])}</b>: ${L(f[1])}</li>`).join('');
const all=[...assets.map(x=>({...x,g:'a'})),...tracks.map(x=>({...x,g:'t'})),...presets.map(x=>({...x,g:'p'}))];
const rowHtml=(x,i)=>`<div class="row"><button class="play" type="button" id="p${i}" aria-label="▶ ${x.n}">${PLAY}</button><div><div class="nm">${x.n}</div><div class="cr">${L(x.d)}</div><div class="bar" id="b${i}"><i></i></div></div><div class="len">${x.l}</div></div>`;
if($('assets'))$('assets').innerHTML=all.map((x,i)=>x.g==='a'?rowHtml(x,i):'').join('');
if($('tracks'))$('tracks').innerHTML=all.map((x,i)=>x.g==='t'?rowHtml(x,i):'').join('');
if($('pres'))$('pres').innerHTML=all.map((x,i)=>x.g==='p'?`<div class="pr"><button class="play" type="button" id="p${i}" aria-label="▶ ${x.n}">${PLAY}</button><div style="flex:1"><div class="nm">${x.n}</div><div class="cr">${L(x.d)}</div><div class="bar" id="b${i}"><i></i></div></div></div>`:'').join('');
const au=new Audio();let ci=-1;
const setBtn=(i,on)=>{const b=$('p'+i);if(b)b.innerHTML=on?PAUSE:PLAY};
all.forEach((x,i)=>{
 if(!$('p'+i))return;
 $('p'+i).addEventListener('click',()=>{
  if(ci===i&&!au.paused){au.pause();return}
  if(ci!==i){if(ci>=0){setBtn(ci,false);document.querySelector('#b'+ci+' i').style.width='0'}au.src=x.f;ci=i}
  document.querySelectorAll('video').forEach(o=>o.pause());const p=au.play();if(p)p.catch(()=>setBtn(i,false));
 });
 $('b'+i).addEventListener('click',e=>{if(ci!==i||!au.duration)return;const r=e.currentTarget.getBoundingClientRect();au.currentTime=(e.clientX-r.left)/r.width*au.duration});
});
au.addEventListener('play',()=>setBtn(ci,true));
au.addEventListener('pause',()=>setBtn(ci,false));
au.addEventListener('ended',()=>setBtn(ci,false));
au.addEventListener('timeupdate',()=>{if(ci<0||!au.duration)return;document.querySelector('#b'+ci+' i').style.width=(au.currentTime/au.duration*100)+'%'});
document.querySelectorAll('video').forEach(x=>x.addEventListener('play',()=>{au.pause();document.querySelectorAll('video').forEach(o=>{if(o!==x)o.pause()})}));

const setLang=l=>{document.documentElement.lang=l;{const h=document.documentElement;if(h.dataset.tpl)document.title=l==='en'?h.dataset.ten:h.dataset.tpl;}document.querySelectorAll('[data-pl]').forEach(o=>{if(o.tagName==='INPUT')o.placeholder=o.dataset[l];else o.textContent=o.dataset[l]});$('lpl').setAttribute('aria-pressed',l==='pl');$('len').setAttribute('aria-pressed',l==='en');try{localStorage.setItem('pz-lang',l)}catch(e){}};
$('lpl').addEventListener('click',()=>setLang('pl'));
$('len').addEventListener('click',()=>setLang('en'));
let saved=null;try{saved=localStorage.getItem('pz-lang')}catch(e){}
setLang(saved||((navigator.language||'pl').toLowerCase().startsWith('pl')?'pl':'en'));

{const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);while(w.nextNode()){const n=w.currentNode;if(/^(SCRIPT|STYLE|TEXTAREA)$/.test(n.parentNode.tagName))continue;n.nodeValue=n.nodeValue.replace(/(^|[\s(\u00a0])([aiouwz]) (?=\S)/gi,'$1$2\u00a0')}}

if($('copy'))$('copy').addEventListener('click',()=>{const s=$('copied');const en=document.documentElement.lang==='en';
 try{navigator.clipboard.writeText('zalewskiaudio@gmail.com').then(()=>s.textContent=en?'Copied':'Skopiowano',()=>s.textContent=en?'Select the address above and copy it':'Zaznacz adres powyżej i skopiuj')}catch(e){s.textContent=en?'Select the address above and copy it':'Zaznacz adres powyżej i skopiuj'}});

if($('brief'))$('brief').addEventListener('submit',e=>{
 e.preventDefault();const f=e.currentTarget,en=document.documentElement.lang==='en';
 const need=['name','email','msg'].filter(n=>!f[n].value.trim());
 if(need.length){f[need[0]].focus();$('fnote').textContent=en?'Please fill in your name, e-mail and a few words about the project.':'Uzupełnij imię, e-mail i kilka słów o projekcie.';return}
 const subj=`Brief: ${f.type.value} – ${f.name.value.trim()}`;
 const body=[`${en?'Name':'Imię / firma'}: ${f.name.value.trim()}`,`E-mail: ${f.email.value.trim()}`,`${en?'Project':'Projekt'}: ${f.type.value}`,`${en?'Deadline':'Termin'}: ${f.deadline.value.trim()||'-'}`,`${en?'Budget':'Budżet'}: ${f.budget.value||'-'}`,'',f.msg.value.trim()].join('\n');
 location.href=`mailto:zalewskiaudio@gmail.com?subject=${encodeURIComponent(subj)}&body=${encodeURIComponent(body)}`;
 $('fnote').textContent=en?'Your e-mail app should open now. If it doesn\'t, write to zalewskiaudio@gmail.com.':'Teraz powinien otworzyć się program pocztowy. Jeśli nie – napisz na zalewskiaudio@gmail.com.';
});
}

{const n=document.querySelector('nav'),b=document.getElementById('menuBtn');
if(n&&b){b.addEventListener('click',()=>{const o=n.classList.toggle('open');b.setAttribute('aria-expanded',o)});
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&n.classList.contains('open')){n.classList.remove('open');b.setAttribute('aria-expanded','false');b.focus()}});
n.querySelectorAll('.mnav a').forEach(a=>a.addEventListener('click',()=>{n.classList.remove('open');b.setAttribute('aria-expanded','false')}));}}

(()=>{const P={"przed":[0.119,0.154,0.709,0.473,0.321,0.768,0.422,0.38,0.194,0.303,0.905,0.595,0.205,0.159,0.211,0.435,0.808,0.43,0.224,0.363,0.637,0.461,0.237,0.224,0.183,0.539,0.546,0.269,0.152,0.171,0.168,0.17,0.174,0.175,0.172,0.164,0.162,0.166,0.158,0.17,0.15,0.158,0.158,0.153,0.154,0.155,0.159,0.162,0.154,0.157,0.614,0.726,0.584,0.487,0.727,0.32,0.688,0.438,0.278,0.296,0.736,0.392,0.191,0.181,0.169,0.186,0.586,0.175,0.736,0.638,0.223,0.156,0.167,0.178,0.183,0.171,0.168,0.162,0.168,0.13],"po":[0.04,0.048,0.632,0.402,0.269,0.757,0.378,0.311,0.112,0.242,0.846,0.571,0.129,0.04,0.13,0.383,0.79,0.389,0.171,0.326,0.596,0.404,0.164,0.16,0.101,0.487,0.489,0.189,0.04,0.04,0.04,0.04,0.04,0.04,0.04,0.04,0.04,0.04,0.04,0.04,0.04,0.04,0.04,0.04,0.04,0.04,0.04,0.04,0.04,0.04,0.522,0.712,0.626,0.395,0.613,0.241,0.674,0.42,0.183,0.203,0.671,0.327,0.04,0.04,0.04,0.073,0.485,0.051,0.749,0.608,0.126,0.04,0.04,0.04,0.04,0.04,0.04,0.04,0.04,0.04]};const g=i=>document.getElementById(i);const A=g('abSa'),B=g('abSb'),cv=g('abCv'),play=g('abPlay'),ico=g('abIco');if(!A)return;let cur='przed',on=false;
const notes={przed:['szum −28 dB','noise −28 dB'],po:['szum −54 dB','noise −54 dB']};
function draw(){const r=cv.getBoundingClientRect(),d=devicePixelRatio||1;cv.width=r.width*d;cv.height=r.height*d;const c=cv.getContext('2d');c.scale(d,d);const pk=P[cur],n=pk.length,w=r.width/n,h=r.height,t=(A.currentTime||0)/(A.duration||7);
for(let i=0;i<n;i++){const v=Math.max(2,pk[i]*h);c.fillStyle=(i/n<t)?(cur==='po'?'#2fae74':'#efebe3'):'#3a3835';c.beginPath();c.roundRect(i*w+w*.18,(h-v)/2,w*.64,v,2);c.fill()}}
function loop(){draw();if(on)requestAnimationFrame(loop)}
function setMode(m){cur=m;g('abA').setAttribute('aria-pressed',m==='przed');g('abB').setAttribute('aria-pressed',m==='po');A.muted=m!=='przed';B.muted=m!=='po';const en=document.documentElement.lang==='en';g('abNote').innerHTML='<span class="pl">'+notes[m][0]+'</span><span class="en">'+notes[m][1]+'</span>';draw()}
function start(){B.currentTime=A.currentTime;Promise.all([A.play(),B.play()]).catch(()=>{});on=true;ico.setAttribute('d','M6 4h4v16H6zM14 4h4v16h-4z');play.setAttribute('aria-label','Pauza');loop()}
function stop(){A.pause();B.pause();on=false;ico.setAttribute('d','M7 4.5v15l13-7.5z');play.setAttribute('aria-label','Odtwórz');draw()}
play.onclick=()=>on?stop():start();g('abA').onclick=()=>setMode('przed');g('abB').onclick=()=>setMode('po');
setInterval(()=>{if(on&&Math.abs(A.currentTime-B.currentTime)>.04)B.currentTime=A.currentTime},500);
g('abWave').addEventListener('pointerdown',e=>{const r=cv.getBoundingClientRect();const t=Math.min(.999,Math.max(0,(e.clientX-r.left)/r.width))*(A.duration||7);A.currentTime=B.currentTime=t;if(!on)start();else draw()});
document.querySelectorAll('audio').forEach(x=>{if(x!==A&&x!==B)x.addEventListener('play',stop)});
addEventListener('resize',draw);setMode('przed')})();
