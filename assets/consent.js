(function(){
  var KEY='cms_hosanna_abo_v1';
  try { if (localStorage.getItem(KEY)) return; } catch (e) {}
  var css = '#cms-bandeau{position:fixed;left:0;right:0;bottom:0;z-index:150;background:#fff;color:#3A4250;border-top:1px solid #d6dfec;box-shadow:0 -4px 16px rgba(0,0,0,.10);padding:10px 96px 10px 16px;font:14px/1.4 system-ui,-apple-system,Segoe UI,sans-serif;display:flex;gap:12px;align-items:center;justify-content:center}'
    + '#cms-bandeau p{margin:0;flex:0 1 640px}#cms-bandeau a{color:#003399;text-decoration:underline}'
    + '#cms-bandeau .cms-abo{background:#F9A825;color:#1a1200;border-radius:10px;padding:8px 16px;font-weight:700;text-decoration:none;min-height:44px;display:inline-flex;align-items:center;flex:none}#cms-bandeau .cms-abo:hover{text-decoration:none}'
    + '#cms-bandeau button{background:transparent;color:#003399;border:1px solid #003399;border-radius:10px;padding:8px 16px;font-weight:600;cursor:pointer;min-height:44px;flex:none}'
    + 'body.has-bandeau{padding-bottom:var(--bandeau-h,72px)}'
    + 'body:has(input:focus,textarea:focus,select:focus) #cms-bandeau{display:none}'
    + '@media (max-width:760px){body.vie-avec-barre #cms-bandeau{bottom:70px}body.has-bandeau.vie-avec-barre{padding-bottom:calc(var(--bandeau-h,72px) + 70px)}}@media (max-width:680px){#cms-bandeau{padding:8px 12px;font-size:13px;flex-wrap:wrap}#cms-bandeau p{flex:1 1 100%}}';
  var st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);
  var box = document.createElement('div');
  box.id = 'cms-bandeau'; box.setAttribute('role','region'); box.setAttribute('aria-label','Recevoir nos conseils santé');
  box.innerHTML = '<p><strong>Votre WhatsApp, votre journal santé.</strong> Conseils utiles, nouveautés médicales et campagnes gratuites ou à prix réduit à Lomé, de temps en temps. C\'est privé : personne ne voit votre numéro. <a href="/confidentialite">Confidentialité</a></p><a class="cms-abo" href="https://whatsapp.com/channel/0029Va9Cjxz17Emo12T6LN0M" target="_blank" rel="noopener">Rejoindre la chaîne</a><button type="button">Plus tard</button>';
  box.querySelector('button').addEventListener('click', function(){
    try { localStorage.setItem(KEY, '1'); } catch (e) {}
    box.remove(); document.body.classList.remove('has-bandeau');
  });
  document.body.appendChild(box);
  document.body.classList.add('has-bandeau');
  document.body.style.setProperty('--bandeau-h', box.offsetHeight+'px');
})();
