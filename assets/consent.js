(function(){
  var KEY='cms_hosanna_info_v1';
  try { if (localStorage.getItem(KEY)) return; } catch (e) {}
  var css = '#cms-bandeau{position:fixed;left:0;right:0;bottom:0;z-index:150;background:#fff;color:#3A4250;border-top:1px solid #d6dfec;box-shadow:0 -4px 16px rgba(0,0,0,.10);padding:10px 96px 10px 16px;font:14px/1.4 system-ui,-apple-system,Segoe UI,sans-serif;display:flex;gap:12px;align-items:center;justify-content:center}'
    + '#cms-bandeau p{margin:0;flex:0 1 640px}#cms-bandeau a{color:#003399;text-decoration:underline}'
    + '#cms-bandeau button{background:#003399;color:#fff;border:0;border-radius:10px;padding:8px 16px;font-weight:600;cursor:pointer;min-height:44px;flex:none}'
    + 'body.has-bandeau{padding-bottom:var(--bandeau-h,72px)}'
    + 'body:has(input:focus,textarea:focus,select:focus) #cms-bandeau{display:none}'
    + '@media (max-width:760px){body.vie-avec-barre #cms-bandeau{bottom:70px}body.has-bandeau.vie-avec-barre{padding-bottom:calc(var(--bandeau-h,72px) + 70px)}}@media (max-width:680px){#cms-bandeau{padding:8px 12px;font-size:13px;flex-wrap:wrap}#cms-bandeau p{flex:1 1 100%}}';
  var st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);
  var box = document.createElement('div');
  box.id = 'cms-bandeau'; box.setAttribute('role','region'); box.setAttribute('aria-label','Information sur les cookies');
  box.innerHTML = '<p>Ce site n\'utilise ni cookie publicitaire ni cookie de suivi. Les statistiques de visite sont anonymes. Pour en savoir plus, lisez notre <a href="/confidentialite">politique de confidentialité</a>.</p><button type="button">J\'ai compris</button>';
  box.querySelector('button').addEventListener('click', function(){
    try { localStorage.setItem(KEY, '1'); } catch (e) {}
    box.remove(); document.body.classList.remove('has-bandeau');
  });
  document.body.appendChild(box);
  document.body.classList.add('has-bandeau');
  document.body.style.setProperty('--bandeau-h', box.offsetHeight+'px');
})();
