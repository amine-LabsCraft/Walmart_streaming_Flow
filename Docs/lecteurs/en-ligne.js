// Chargé uniquement sur Pages. Les articles intégrés au lecteur gardent leur navigation interne.
(() => {
  const base = new URL('../', location.href);
  const github = 'https://github.com/amine-LabsCraft/Walmart_streaming_Flow/blob/main/';
  function route(link) {
    const url = new URL(link.href);
    if (!url.href.startsWith(base.href) || url.pathname === location.pathname || link.hasAttribute('download')) return;
    const path = url.pathname.slice(base.pathname.length);
    if (/\.(?:html|mp[34]|vtt|zip|pdf|png|svg)$/i.test(path) || !path) return;
    if (link.id !== 'original' && window.mediatheque?.texts?.[link.getAttribute('href')]) return;
    link.href = github + path + url.hash;
  }
  const update = node => {
    if (node.matches?.('a[href]')) route(node);
    node.querySelectorAll?.('a[href]').forEach(route);
  };
  update(document);
  new MutationObserver(events => {
    for (const e of events) {
      if (e.type === 'attributes') update(e.target);
      else e.addedNodes.forEach(update);
    }
  }).observe(document.body, {childList:true, subtree:true, attributeFilter:['href']});
})();
