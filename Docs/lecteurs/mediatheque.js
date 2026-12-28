'use strict';
(() => {
  const $ = id => document.getElementById(id);
  if (!window.mediatheque) {
    $('count').innerHTML = 'Catalogue indisponible. <a href="README.md">Ouvrir le sommaire</a>';
    return;
  }
  const { items, texts, tracks } = window.mediatheque;
  const labels = {selection:'Sélection', rapports:'Rapports', guides:'Guides', parcours:'Parcours', images:'Images', videos:'Vidéos', audios:'Audios', soutenance:'Soutenance', tout:'Tout'};
  const selection = ['films/presentation.mp4','Rapport/Professionnel/a-remettre/rapport.pdf','Rapport/Final/Rapport/Walmart_Streaming_Flow_Rapport_PFE.pdf',
    '../powerbi/rapport/Walmart_Streaming_Flow.html','../powerbi/rapport/alertes/demonstration.md',
    'ARCHITECTURE.md','RUNBOOK.md','ALERTES_MAGASINS.md','DATA_MODEL.md','film.html#prologue','films/README.md'];
  const paths = new Map(items.map(item => [item.path, item]));
  const normalize = text => text.normalize('NFD').replace(/\p{Diacritic}/gu,'').toLowerCase();
  const slug = text => text.trim().toLowerCase().replace(/[^\p{L}\p{N}_ -]/gu,'').replaceAll(' ','-');
  const type = item => item.path.split('#')[0].split('.').pop().toUpperCase();
  const el = (tag, text, cls) => {
    const node = document.createElement(tag);
    if (text) node.textContent = text;
    if (cls) node.className = cls;
    return node;
  };
  const group = () => Object.hasOwn(labels,location.hash.slice(1)) ? location.hash.slice(1) : 'selection';
  for (const item of items) {
    item.search = normalize([item.title,item.note,item.path,item.tags,labels[item.group],(texts[item.path]||'').replace(/<[^>]*>/g,' ')].join(' '));
  }
  for (const [id,name] of Object.entries(labels)) {
    const a = el('a',name);
    a.href = '#' + id;
    a.onclick = event => {
      if(event.ctrlKey || event.metaKey || event.shiftKey) return;
      event.preventDefault();
      if (id === 'selection') $('search').value = '';
      if (group() !== id) history.pushState(null,'','#'+id);
      render();
    };
    $('tabs').append(a);
  }
  const list = $('list');
  function render() {
    const selected = group();
    const query = normalize($('search').value.trim()).split(/\s+/).filter(Boolean);
    const all = selected === 'tout' || (selected === 'selection' && query.length);
    const filtered = all ? items : selected === 'selection' ? selection.map(p => paths.get(p)) : items.filter(it => it.group === selected);
    const show = filtered.filter(it => query.every(word => it.search.includes(word)));
    if(query.length) show.sort((a,b) => score(b)-score(a));
    function score(it) {return query.filter(word => normalize(it.title).includes(word)).length;}
    for (const tab of $('tabs').children) {
      if (tab.hash === '#' + (all?'tout':selected)) tab.setAttribute('aria-current','page');
      else tab.removeAttribute('aria-current');
    }
    list.replaceChildren();
    list.className = selected === 'images' ? 'gallery' : '';
    $('count').textContent = (!query.length && selected === 'selection') ? 'Pour préparer la soutenance' :
      (show.length ? show.length + (show.length === 1 ? ' ressource' : ' ressources') : 'Aucun résultat. Essayez un autre mot ou une autre rubrique.');
    $('clear').hidden = !query.length && selected === 'tout';
    if (selected === 'selection' && !query.length) $('clear').hidden = true;
    $('clear').textContent = query.length ? 'Effacer la recherche ×' : 'Tout afficher →';
    for(const it of show) {
      const a = el('a',null,'entry');
      a.href = it.path;
      const code = type(it);
      const icon = el('span',code,'tipo');
      icon.dataset.type = code;
      if (selected === 'images') {
        const img = el('img');
        img.loading = 'lazy'; img.alt = ''; img.src = it.path;
        a.append(img);
      }
      const desc = el('div',null,'desc');
      desc.append(el('strong',it.title), el('small',it.note));
      a.append(icon,desc,el('span',code === 'ZIP' ? '↓' : '↗','arrow'));
      if(['PDF','HTML','PPTX'].includes(code)) {
        a.target='_blank'; a.rel='noopener';
      }
      list.append(a);
    }
  }

  const reader = $('reader'), content = $('content');
  const stack = [];
  let current = null, subtitleURL = null;
  function stop() {
    for (const media of content.querySelectorAll('video,audio')) media.pause();
    content.replaceChildren();
    if (subtitleURL) { URL.revokeObjectURL(subtitleURL); subtitleURL = null; }
  }
  function openItem(it, anchor='', top=0, fromBack=false) {
    if(current && !fromBack) stack.push({it:current,top:content.scrollTop});
    stop();
    current = it;
    $('back').hidden = !stack.length;
    $('title').textContent = it.title;
    $('original').href = it.path;
    const related = $('related');
    related.hidden = true;
    if (it.guide || it.track) {
      related.href = it.guide || it.transcript || (it.track.includes('parcours') ? 'films/README.md' : 'ticket-42.md');
      related.textContent = it.guide ? 'Rejoindre cette étape →' : 'Lire la transcription';
      related.hidden = false;
    }
    const code = type(it);
    const playable = code === 'MP4' || code === 'MP3';
    $('original').textContent = playable ? 'Télécharger le ' + code + ' ↓' : 'Ouvrir le fichier ↗';
    $('original').toggleAttribute('download', playable);
    if (code === 'MD') {
      const article = el('article');
      // Le générateur ne conserve que les balises et attributs autorisés.
      article.innerHTML = texts[it.path];
      for (const h of article.querySelectorAll('h1,h2,h3,h4,h5,h6')) h.dataset.id ||= slug(h.textContent);
      content.append(article);
    } else if (['PNG','SVG'].includes(code)) {
      const image = el('img');
      image.alt = it.title; image.src = it.path; content.append(image);
    } else {
      const media = el(code==='MP4' ? 'video' : 'audio');
      media.controls = true; media.playsInline = true;
      media.preload = 'metadata';
      if (it.poster) media.poster = it.poster;
      const chapter = code === 'MP4' && /^t=\d+$/.test(anchor);
      media.addEventListener('error', () => {
        if (!media.isConnected) return;
        const message = el('p', 'Lecture indisponible dans ce navigateur. Téléchargez le fichier ci-dessous pour le lire sur votre appareil.');
        message.setAttribute('role','alert');
        content.append(message);
      }, {once:true});
      media.src = it.path + (chapter ? '#' + anchor : '');
      if(it.track && code==='MP4') {
        const track = el('track');
        // Les films du ticket ont déjà du texte incrusté. Le nouveau film
        // propose une piste facultative via le menu des sous-titres.
        track.kind='subtitles'; track.label='Français'; track.srclang='fr';
        subtitleURL = URL.createObjectURL(new Blob([tracks[it.track]], {type:'text/vtt'}));
        track.src=subtitleURL; media.append(track); track.track.mode='hidden';
      }
      const start = el('button', code === 'MP4' ? '▶ Lancer la vidéo' : '▶ Écouter le récit', 'start-media');
      start.type = 'button';
      start.hidden = true;
      const from = chapter ? Number(anchor.slice(2)) : 0;
      let silent = false;
      const sound = on => {
        silent = !on;
        media.muted = !on;
        start.textContent = on ? '▶ Lancer la vidéo' : 'Activer le son';
        // Seul le film principal n'a pas de texte dans l'image. Il montre ses sous-titres tant que le son est coupé.
        if (it.path === 'films/presentation.mp4') media.textTracks[0].mode = on ? 'hidden' : 'showing';
      };
      const play = () => {
        media.play().catch(() => {
          if (!media.isConnected || media.error || !media.paused) return;
          start.hidden = false;
          // Avant le premier geste, un navigateur refuse souvent le son. L'histoire commence alors sans lui.
          if (code === 'MP4' && !silent && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
            sound(false);
            media.play().catch(() => sound(true));
          }
        });
      };
      start.onclick = () => {
        start.hidden = true;
        if (silent) {
          sound(true);
          if (media.currentTime < from + 12) media.currentTime = from;
        }
        play();
      };
      media.addEventListener('volumechange', () => {
        if (silent && !media.muted) { sound(true); start.hidden = true; }
      });
      media.addEventListener('playing', () => { if (!silent) start.hidden = true; });
      content.append(start,media);
      play();
    }
    if(!reader.open) reader.showModal();
    $('close').focus({preventScroll:true});
    content.scrollTop = top;
    if(anchor) {
      const target = Array.from(content.querySelectorAll('[data-id]')).find(n=>n.dataset.id===decodeURIComponent(anchor));
      if(target) {
        for(let n=target.parentElement;n && n!==content;n=n.parentElement) if(n.tagName==='DETAILS') n.open=true;
        target.scrollIntoView({block:'start'});
      }
    }
  }
  document.addEventListener('click', e => {
    const link = e.target.closest('a[href]');
    if (!link || link.id==='original' || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey || e.defaultPrevented) return;
    const [path,hash] = link.getAttribute('href').split('#');
    const it = paths.get(path);
    if (!path && hash && Object.hasOwn(labels,hash)) {
      e.preventDefault(); go(hash); return;
    }
    if(it && ['MD','SVG','PNG','MP3','MP4'].includes(type(it))) {
      e.preventDefault(); openItem(it, hash);
    } else if(path==='index.html' && hash && Object.hasOwn(labels,hash)) {
      e.preventDefault(); reader.close(); go(hash);
    }
  });
  $('close').onclick=()=>reader.close();
  $('back').onclick=()=>{const state=stack.pop(); if(state) openItem(state.it,'',state.top,true);};
  reader.onclose=()=>{
    stop();stack.length=0;current=null;
    const url = new URL(location.href);
    if (url.searchParams.has('media') && location.protocol !== 'file:') {
      url.searchParams.delete('media');
      if (/^#t=\d+$/.test(url.hash)) url.hash = '';
      history.replaceState(null, '', url);
    }
  };
  reader.onclick=e=>{if(e.target===reader) reader.close();};
  $('play').onclick=()=>openItem(paths.get('ticket-42-parcours.mp4'));
  $('listen').onclick=()=>openItem(paths.get('ticket-42-parcours.mp3'));
  $('search').oninput=render;
  $('clear').onclick=()=>{
    if ($('search').value) { $('search').value=''; render(); $('search').focus(); }
    else go('tout');
  };
  function go(hash) {
    $('search').value='';
    history.pushState(null,'','#'+hash);
    render(); $('collection').scrollIntoView();
  }
  $('ticket').onclick=()=>{
    const next = $('ticket').getAttribute('aria-pressed') === 'false';
    $('ticket').setAttribute('aria-pressed',String(next));
    $('ticket').setAttribute('aria-label',next?'Le total net après retour est de zéro dollar. Revoir le ticket du lundi':'Voir le calcul après le retour de la commande');
    $('day').textContent=next?'MARDI':'LUNDI';
    $('hour').textContent=next?'APRÈS 11 H':'14 H 05';
    const rows=next?[['Lundi','42,00 $'],['Retour','−42,00 $'],['Lignes gardées','3']]:[['02 × 6,47','12,94 $'],['01 × 19,90','19,90 $'],['01 × 9,16','9,16 $']];
    document.querySelectorAll('.details .line').forEach((row,i)=>rows[i].forEach((v,j)=>row.children[j].textContent=v));
    $('sum').textContent=next?'0,00 $':'42,00 $';
    $('what').textContent=next?'CA NET':'TOTAL';
    $('flip').textContent=next?'↙ Revoir le lundi':'Voir le lendemain ↗';
  };
  function navigate() {
    render();
    if(location.hash) $('collection').scrollIntoView();
  }
  window.addEventListener('hashchange',navigate);
  navigate();
  // Une adresse de lecture ne peut ouvrir qu'un média déjà présent dans le catalogue.
  const requested = paths.get(new URLSearchParams(location.search).get('media'));
  if (requested && ['MP4','MP3'].includes(type(requested))) {
    const start = /^#t=\d+$/.test(location.hash) ? location.hash.slice(1) : '';
    openItem(requested, start);
  }
})();
