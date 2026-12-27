// Lecteur autonome. Tous les textes viennent des guides et des séquences du projet.
(() => {
  'use strict';
  const $ = id => document.getElementById(id);
  const scenes = JSON.parse($('filmData').textContent);
  const groups = scenes.filter((s,i)=>s.chapter!==scenes[i-1]?.chapter);
  const total = scenes.reduce((n,s)=>n+s.seconds,0);
  const labels = ['Début','La caisse','Livraison','Le panier','L’enquête','Power BI','Contrôle','Preuves','Le jury'];
  const types = {intro:'Le rôle',detail:'En détail',question:'Réflexion',answer:'Vérification',story:'Le ticket',clip:'Résumé'};
  const time = t => new Date(Math.floor(t)*1000).toISOString().slice(t>=3600?11:14,19);
  const button = (title,fn) => {
    const b=document.createElement('button');
    b.type='button'; b.textContent=title; b.onclick=fn;
    return b;
  };
  const normalize = str => str.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'');
  const indexOf = id => scenes.findIndex(s=>s.id===id);
  const video=$('video'), synth=window.speechSynthesis;
  const memory='walmart.ticket42.projection.v1';
  let pos=0,part=0,offset=0,running=false,finished=false,rate=1;
  let clipTimer=0;
  let last=performance.now(),voice,utterance,startedAt=0,spokenUntil=0,voiceFailed=false,clipFailed=false;
  const scene=()=>scenes[pos];
  const cue=()=>scene().cues[part];
  const elapsed=()=>scene().cues.slice(0,part).reduce((n,c)=>n+c.seconds,0)+offset;
  const hasNext=()=>part<scene().cues.length-1 || pos<scenes.length-1;
  const textOnly = str=>str.replaceAll('`','');
  const getBookmark=()=>{try{return JSON.parse(localStorage.getItem(memory))}catch{return null}};
  const saved=getBookmark();
  function bookmark() {
    try {
      if (finished) localStorage.removeItem(memory);
      else if (pos || part) localStorage.setItem(memory,JSON.stringify({id:scene().id,part}));
    } catch { /* La visite fonctionne aussi sans stockage local. */ }
  }
  function voices(){
    voice=synth?.getVoices().filter(v=>v.localService && /^fr([-_]|$)/i.test(v.lang))
      .sort((a,b)=>Number(b.lang==='fr-FR')-Number(a.lang==='fr-FR'))[0];
    $('sound').options[0].disabled=!voice;
    if (!voice && $('sound').value==='voice') $('sound').value='clips';
    else if (voice && !running && !$('sound').dataset.picked) $('sound').value='voice';
    info();
  }
  function info(){
    const sound=$('sound').value;
    const hint=finished ? 'Fin du récit. Vous pouvez revenir au prologue ou revoir un chapitre.' :
      voiceFailed && sound==='voice' ? 'La lecture vocale est indisponible. Les explications continuent à l’écran.' :
      clipFailed && cue().kind==='clip' ? 'Vidéo indisponible. Le résumé reste affiché en toutes lettres.' :
      sound==='voice' ? 'Lecture française sur cet appareil. Les scènes animées gardent leur narration enregistrée.' :
      sound==='clips' ? 'Les explications défilent en texte. Les treize scènes sont sonorisées.' :
      'Lecture silencieuse. Les explications et les résumés restent visibles.';
    $('notice').textContent=hint+(!finished && !$('auto').checked ? ' Arrêt à la fin de chaque dossier.' : '');
  }
  function stopSound(){
    clearTimeout(clipTimer);
    if (utterance) {
      utterance.onend=null; utterance.onerror=null; utterance=null;
      synth.cancel();
    }
    video.pause();
  }
  // Chaque extrait lit une plage du même MP4. La limite dépend de l'horloge
  // du média, y compris après une pause, une recherche ou un changement de vitesse.
  function clipPosition(){
    return Math.max(0, Math.min(cue().seconds, video.currentTime-cue().start));
  }
  function planClipEnd(){
    clearTimeout(clipTimer);
    if (!running || clipFailed || cue().kind!=='clip' || video.seeking || video.paused) return;
    const delay=(cue().seconds-clipPosition())*1000/video.playbackRate;
    if (delay<=10) { next(false); return; }
    // Vérifier de nouveau la position réelle si la lecture a attendu le décodage.
    clipTimer=setTimeout(planClipEnd,Math.max(4,delay-8));
  }
  for (const event of ['playing','seeked','ratechange']) video.addEventListener(event,planClipEnd);
  video.addEventListener('ended',()=>{
    if (video.ended && running && !clipFailed && cue().kind==='clip') next(false);
  });
  function spoken(str){
    return textOnly(str).replace(/(\d+),(\d+)\s*\$/g,'$1 dollars et $2 centimes')
      .replace(/(\d+)\s*\$/g,'$1 dollars').replace(/(\d+) h (\d\d)/g,'$1 heures $2')
      .replace(/(\d+) h\b/g,'$1 heures').replace(/\bDAX\b/g,'dax')
      .replace(/\bdbt\b/gi,'dé bé té').replace(/\bDAG\b/g,'dag').replace(/\bPower BI\b/gi,'Power bi aï')
      .replace(/\bPostgreSQL\b/g,'Postgres').replaceAll('_',' ');
  }
  function startSound(){
    const item=cue();
    stopSound();
    startedAt=performance.now();
    spokenUntil=0;
    if (item.kind==='clip') {
      clipFailed=false;
      video.muted=$('sound').value==='silent';
      video.playbackRate=rate;
      const target=item.start+offset;
      if (video.ended || Math.abs(video.currentTime-target)>.001) video.currentTime=target;
      video.play().catch(error=>{
        if (item!==cue() || !running || error.name==='AbortError') return;
        clipFailed=true; info();
      });
    } else if (voice && !voiceFailed && $('sound').value==='voice') {
      const message=spoken(item.title+'. '+item.text).split(/\s+/);
      // En reprise, revenir au début de la phrase pour conserver le contexte.
      let start=Math.floor(message.length*offset/item.seconds);
      while (start>0 && !/[.!?]$/.test(message[start-1])) start--;
      const u=new SpeechSynthesisUtterance(message.slice(start).join(' '));
      u.lang=voice.lang; u.voice=voice; u.rate=rate;
      u.onend=()=>{ if (u===utterance) {utterance=null;spokenUntil=performance.now()+450/rate} };
      u.onerror=()=>{ if(u===utterance){voiceFailed=true;utterance=null;info()} };
      utterance=u;
      synth.speak(u);
    }
  }
  function drawTime(){
    const t=Math.min(scene().seconds,elapsed());
    $('seek').value=t;
    $('elapsed').textContent=time(t);
    $('seek').setAttribute('aria-valuetext',time(t)+' sur '+time(scene().seconds));
  }
  function setRun(value){
    if (finished && value) { go(0,0,true); return; }
    // Mémoriser l'instant exact, pas celui du dernier rafraîchissement de la barre.
    if (running && !finished && cue().kind==='clip' && !clipFailed && !video.paused && !video.seeking) {
      video.pause();
      offset=clipPosition();
      drawTime();
    }
    running=value;
    $('play').textContent=finished?'↺ Revoir le film':running?'Ⅱ Pause':elapsed()===0&&!pos?'▶ Lancer le film':'▶ Lecture';
    if (running) {
      $('resumeBox').hidden=true;
      $('more').open=false;
      bookmark();
      startSound();
    } else stopSound();
    last=performance.now();
    info();
  }
  function showCue(play){
    const s=scene(), c=cue();
    const intro=!pos&&!part, clip=c.kind==='clip';
    $('opening').hidden=!intro;
    $('picture').hidden=$('clue').hidden=intro||clip;
    video.hidden=!clip;
    // À l'arrêt, montrer la scène après le volet jaune. La lecture repart du repère exact.
    if (clip && !play) video.currentTime=c.start+(offset || 1.65);
    if (!clip&&!intro) {
      $('diagram').src=c.image||s.image;
      $('diagram').alt=c.image ? c.title+' · '+s.title : s.steps;
      $('key').textContent=s.key;
      $('caption').textContent=c.image ? c.title : s.steps;
    }
    $('cueCount').textContent='Passage '+(part+1)+' sur '+s.cues.length;
    $('type').textContent=clip&&!part?'En images':types[c.kind];
    $('cueTitle').textContent=c.title;
    $('copy').replaceChildren();
    c.text.split('`').forEach((str,n)=>{
      if (n%2) {const code=document.createElement('code');code.textContent=str;$('copy').append(code)}
      else $('copy').append(str);
    });
    $('reveal').hidden=c.kind!=='question';
    $('back').disabled=pos===0 && part===0;
    $('forward').disabled=!hasNext();
    Array.from($('notes').children).forEach((b,i)=>i===part ? b.setAttribute('aria-current','step') : b.removeAttribute('aria-current'));
    drawTime();
  }
  function showFolder(){
    const s=scene();
    const name=pos ? 'Chapitre '+s.chapter+' · '+s.chapterTitle : 'Walmart Streaming Flow · Prologue';
    $('chapter').textContent=name;
    $('heading').textContent=s.title;
    document.title=s.title+' · Le ticket de 42 $';
    $('position').textContent=pos ? 'Dossier '+pos+' / '+(scenes.length-1) : 'Racine';
    $('duration').textContent='≈ '+time(s.seconds);
    $('length').textContent=time(s.seconds);$('seek').max=s.seconds;
    $('guide').href=s.readme;
    $('guide').textContent=pos ? 'README du dossier' : 'README racine';
    $('location').textContent=pos ? s.folder : 'Walmart Streaming Flow / README.md';
    $('file').href=s.source;
    $('file').textContent=pos ? decodeURIComponent(s.source.split('/').pop()) : 'Trajet de la vente';
    $('browse').href='visite.html#'+(pos ? s.id : scenes[1].id);
    $('prevFolder').hidden=!pos;
    $('prevFolder').textContent='← '+(pos>1?scenes[pos-1].title:'Prologue');
    $('nextFolder').textContent=pos===scenes.length-1 ? 'Revoir le prologue ↺' : 'Ensuite · '+scenes[pos+1].title+' →';
    $('directory').textContent='Tout lire · '+s.folder;
    $('notes').replaceChildren(...s.cues.map((c,i)=>{
      const b=button((i+1)+'. '+c.title,()=>{go(pos,i,false);$('more').open=false;window.scrollTo(0,0)});
      const line=document.createElement('span');line.textContent=textOnly(c.text);b.append(line);return b;
    }));
    Array.from($('acts').children).forEach((b,i)=>{
      b.classList.toggle('past',i<s.chapter);
      if (i===s.chapter) b.setAttribute('aria-current','step');
      else b.removeAttribute('aria-current');
    });
    if (location.hash!=='#'+s.id) {
      try{history.replaceState(null,'','#'+s.id)}catch{location.hash=s.id}
    }
  }
  function go(n,p=0,play=running,seconds=0){
    if(!scenes[n]?.cues[p]) return;
    const changed=pos!==n || !$('heading').textContent;
    stopSound();finished=false;
    pos=n;part=p;offset=seconds;
    if(changed){$('more').open=false;showFolder()}
    showCue(play);setRun(play);
    if (pos||part) $('resumeBox').hidden=true;
  }
  function next(manual){
    if (part+1<scene().cues.length) go(pos,part+1);
    else if (pos+1<scenes.length) go(pos+1,0,running&&(manual||$('auto').checked));
    else {
      offset=cue().seconds;finished=true;drawTime();setRun(false);bookmark();
    }
  }
  function tick(){
    if(!running) return;
    const now=performance.now(),delta=Math.min(.45,(now-last)/1000);
    last=now;
    const c=cue();
    if (c.kind==='clip'&&!clipFailed) {
      if(!video.seeking) {
        offset=clipPosition();
        if(video.ended || offset>=c.seconds-.010*rate) {next(false);return}
      }
      if (now-startedAt>1000*(c.seconds/rate+4)) {clipFailed=true;video.pause();info()}
    } else {
      offset=Math.min(c.seconds,offset+delta*rate);
      if (utterance && now-startedAt>1000*(c.seconds*2.8/rate+6)) {
        stopSound();voiceFailed=true;info();
      }
      if (offset>=c.seconds && !utterance && now>=spokenUntil){next(false);return}
    }
    drawTime();
  }
  groups.forEach(g=>{
    const b=button((g.chapter?g.chapter+' · ':'')+labels[g.chapter],()=>go(g.episode));
    b.dataset.n=g.chapter||'▶';b.title=g.chapterTitle;b.setAttribute('aria-label',g.chapterTitle);
    $('acts').append(b);
  });
  function plan(){
    const q=normalize($('search').value).trim().split(/\s+/);
    const list=$('contents');list.replaceChildren();
    let lastChapter=-1;
    for(const s of scenes) {
      const text=normalize([s.title,s.chapterTitle,s.folder,s.source,...s.cues.map(c=>c.text+' '+c.title)].join(' '));
      if (!q.every(word=>text.includes(word))) continue;
      if (s.chapter!==lastChapter) {
        const h=document.createElement('h3');
        h.textContent=s.chapter?'Chapitre '+s.chapter+' · '+s.chapterTitle:'Prologue';
        list.append(h);lastChapter=s.chapter;
      }
      const b=button((s.episode ? s.episode+'. ':'')+s.title,()=>{
        $('index').close();go(s.episode,0,wasRunning);window.scrollTo(0,0);
      });
      const span=document.createElement('span');span.textContent=time(s.seconds);
      const path=document.createElement('small');path.textContent=s.folder;
      b.append(span,path);list.append(b);
      if(s===scene()) b.setAttribute('aria-current','step');
    }
    if (!list.children.length) list.textContent='Aucun dossier trouvé. Essayez un autre terme.';
  }
  let wasRunning=false;
  function openModal(id){
    wasRunning=running;setRun(false);$(id).showModal();
  }
  $('menu').onclick=()=>{
    $('search').value='';plan();openModal('index');
    $('contents').querySelector('[aria-current]')?.scrollIntoView({block:'center'});
    $('search').focus();
  };
  $('search').oninput=plan;
  $('picture').onclick=()=>{
    $('large').src=$('diagram').src;$('large').alt=$('diagram').alt;
    $('zoomTitle').textContent=scene().title;openModal('zoom');
  };
  document.querySelectorAll('[data-dismiss]').forEach(b=>b.onclick=()=>b.closest('dialog').close());
  $('play').onclick=()=>setRun(!running);
  $('back').onclick=()=>part?go(pos,part-1):go(pos-1,scenes[pos-1]?.cues.length-1);
  $('forward').onclick=$('reveal').onclick=()=>next(true);
  $('prevFolder').onclick=()=>go(pos-1);
  $('nextFolder').onclick=()=>pos+1<scenes.length?go(pos+1):go(0,0,false);
  $('speed').onchange=()=>{rate=Number($('speed').value);if(running)setRun(true)};
  $('auto').onchange=info;
  $('sound').onchange=()=>{
    $('sound').dataset.picked='1';voiceFailed=false;
    if (running) setRun(true);else info();
  };
  $('seek').oninput=()=>{
    let left=Math.min(Number($('seek').value),scene().seconds-.05),i=0;
    while (left>=scene().cues[i].seconds){left-=scene().cues[i++].seconds}
    go(pos,i,running,left);
  };
  $('more').ontoggle=()=>{if($('more').open)setRun(false)};
  $('full').hidden=!document.fullscreenEnabled;
  $('full').onclick=()=>document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen();
  document.querySelectorAll('a[target="_blank"]').forEach(link=>link.onclick=()=>setRun(false));
  document.addEventListener('visibilitychange',()=>{if(document.hidden&&running)setRun(false)});
  window.addEventListener('pagehide',()=>{setRun(false)});
  window.addEventListener('hashchange',()=>{
    const n=indexOf(location.hash.slice(1));
    if(n>=0)go(n,0,false);
  });
  $('home').onclick=e=>{e.preventDefault();go(0,0,false)};
  document.addEventListener('keydown',e=>{
    if(e.altKey||e.ctrlKey||e.metaKey||document.querySelector('dialog[open]')||e.target.matches('input,select,summary,a'))return;
    if (e.key==='ArrowRight') $('forward').click();
    else if (e.key==='ArrowLeft') $('back').click();
    else if (e.key===' ' && !e.target.matches('button')) $('play').click();
    else return;
    e.preventDefault();
  });
  $('total').textContent=(scenes.length-1)+' dossiers · Environ '+time(total)+' à vitesse normale';
  go(Math.max(0,indexOf(location.hash.slice(1))));
  voices();synth?.addEventListener('voiceschanged',voices);
  if(saved && (!pos || saved.id===scene().id) && scenes[indexOf(saved.id)]?.cues[saved.part]){
    const n=indexOf(saved.id);
    $('resumeBox').hidden=false;
    $('resume').textContent='Reprendre · '+scenes[n].title+' · Passage '+(saved.part+1);
    $('resume').onclick=()=>go(n,saved.part,true);
  }
  window.setInterval(tick,90);
})();
