/* Thème « Phare » : scène de l'accueil. */
(function(){
var T={fr:['Un repère<br>dans la tempête.','Quand ça secoue, tu sais quoi faire et pourquoi.'],
en:['A light<br>in the storm.','When markets get rough, you know what to do and why.'],
he:['נקודת אור<br>בתוך הסערה.','כשהשוק סוער, יודעים מה לעשות ולמה.']};
var L='<svg class="skl" viewBox="0 0 150 290"><defs><linearGradient id="skf" x1="1" x2="0" y1="0" y2="0"><stop offset="0" stop-color="#fff"/><stop offset=".3" stop-color="#fff" stop-opacity=".75"/><stop offset=".62" stop-color="#fff" stop-opacity="0"/></linearGradient><mask id="skm" maskUnits="userSpaceOnUse" x="-1600" y="-400" width="1700" height="900"><rect x="-1600" y="-400" width="1680" height="900" fill="url(#skf)"/></mask></defs><g class="skbeam" mask="url(#skm)"><polygon points="76,70 -1600,-200 -1600,360" fill="var(--beam2)"/><polygon points="76,70 -1600,-40 -1600,200" fill="var(--beam)"/></g>'+
'<polygon points="52,56 76,32 100,56" fill="#e4572e"/><rect x="58" y="55" width="36" height="30" rx="4" fill="#ffe7a3"/>'+
'<polygon points="62,85 90,85 97,272 55,272" fill="var(--tow)"/>'+
'<polygon points="60.5,128 91.5,128 92.2,146 59.8,146" fill="#e4572e"/><polygon points="58.6,182 93.4,182 94.1,200 57.9,200" fill="#e4572e"/><polygon points="56.8,236 95.2,236 95.9,254 56.1,254" fill="#e4572e"/>'+
'<path d="M-12 284 Q76 258 164 284 L164 292 L-12 292Z" fill="var(--isl)"/></svg>';
var B='<svg class="skb" viewBox="0 0 60 60"><polygon points="30,6 30,40 48,40" fill="#ffe7a3"/><polygon points="6,43 56,43 49,56 13,56" fill="var(--tow)"/></svg>';
var S='<svg class="sksea" viewBox="0 0 400 74" preserveAspectRatio="none"><path d="M0 20 Q50 12 100 18 T200 18 T300 16 T400 20 V74 H0Z" fill="var(--sea1)"/><path d="M0 44 Q60 36 120 42 T240 42 T400 40 V74 H0Z" fill="var(--sea2)"/></svg>';
var SC='<div class="sksc" aria-hidden="true">'+L+S+B+'</div>';
window.__skinHero=function(k){var t=T[document.documentElement.lang]||T.fr;
return k==='gate'?'<div class="skh big"><h1>'+t[0]+'</h1><p class="lead">'+t[1]+'</p>'+SC+'</div>':'<div class="skh mini">'+SC+'</div>'};
})();
