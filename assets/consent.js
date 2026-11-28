/* CMI consent-first, Basic Consent Mode; reference MoreNumTegra V3, no foreign IDs. */
(function(w,d){
"use strict";
if(w.CMIConsent)return;
const KEY="cmi.consent.v1",TTL=365*86400000,HOST="www.corretormelhoresimoveis.com.br",GTM="GTM-NG96WGN9";
const live=w.location.protocol==="https:"&&w.location.hostname===HOST;
// Fail closed until published container and privacy owner are verified.
// Switch only in this release branch after documentary evidence and explicit activation.
const ENABLE_GTM=false;
let state=null,started=false,banner=null,manage=null;
w.dataLayer=w.dataLayer||[];
function gtag(){w.dataLayer.push(arguments);}
function flags(p){return {analytics_storage:p?.analytics===true?"granted":"denied",ad_storage:"denied",ad_user_data:"denied",ad_personalization:"denied",security_storage:"granted"};}
gtag("consent","default",flags(null));
gtag("set","ads_data_redaction",true);
gtag("set","url_passthrough",false);
function read(){try{const p=JSON.parse(w.localStorage.getItem(KEY));const now=Date.now();return p&&p.version===1&&typeof p.analytics==="boolean"&&Number.isSafeInteger(p.savedAt)&&p.savedAt<=now&&p.expiresAt===p.savedAt+TTL&&p.expiresAt>now?p:null;}catch{return null;}}
function allowed(){return live&&ENABLE_GTM&&state?.analytics===true;}
function load(){if(!allowed()||started)return;started=true;w.dataLayer.push({"gtm.start":Date.now(),event:"gtm.js"});const s=d.createElement("script");s.async=true;s.src="https://www.googletagmanager.com/gtm.js?id="+GTM;d.head.appendChild(s);}
function clean(){try{for(const pair of d.cookie.split(";")){const k=pair.split("=")[0].trim();if(!/^(_ga(?:_|$)|_gid$|_gat(?:_|$)|_gcl_)/.test(k))continue;for(const dom of ["","; domain=www.corretormelhoresimoveis.com.br","; domain=corretormelhoresimoveis.com.br"])d.cookie=k+"=; Max-Age=0; path=/; Secure; SameSite=Lax"+dom;}}catch{}}
function apply(p){state=p;gtag("consent","update",flags(p));load();}
function refresh(){if(banner)banner.hidden=!!state;if(manage)manage.hidden=false;}
function save(analytics){const old=state,now=Date.now(),p={version:1,analytics:analytics===true,savedAt:now,expiresAt:now+TTL};let persisted=true;try{w.localStorage.setItem(KEY,JSON.stringify(p));}catch{persisted=false;}apply(p);refresh();if(!persisted&&banner){banner.hidden=false;banner.querySelector("[data-warning]").hidden=false;}if(old?.analytics&&!p.analytics){clean();if(started)w.location.reload();}else manage?.focus();}
function open(){if(!banner)return;banner.hidden=false;banner.querySelector("[data-options]").hidden=true;banner.querySelector("[data-custom]").setAttribute("aria-expanded","false");banner.querySelector("[data-reject]").focus();}
function mount(){manage=d.getElementById("cookie-settings");banner=d.createElement("aside");banner.className="cmi-consent";banner.setAttribute("aria-label","Privacidade e cookies");banner.innerHTML='<strong>Privacidade e cookies</strong><p>Com sua autorização, usamos análise de navegação. O site funciona sem cookies de análise. Publicidade permanece desativada.</p><div class="cmi-consent-actions"><button type="button" data-accept>Aceitar análise</button><button type="button" data-reject>Recusar</button><button type="button" data-custom aria-expanded="false">Personalizar preferências</button></div><div data-options hidden><label><input type="checkbox" checked disabled> Essenciais sempre ativos</label><label><input type="checkbox" data-analytics> Análise de navegação</label><button type="button" data-save>Salvar preferências</button></div><p data-warning hidden role="status">Não foi possível guardar a escolha neste navegador.</p><a href="#privacidade">Como usamos cookies</a>';d.body.appendChild(banner);manage?.addEventListener("click",open);banner.querySelector("[data-accept]").addEventListener("click",()=>save(true));banner.querySelector("[data-reject]").addEventListener("click",()=>save(false));banner.querySelector("[data-custom]").addEventListener("click",function(){const o=banner.querySelector("[data-options]");o.hidden=!o.hidden;this.setAttribute("aria-expanded",String(!o.hidden));banner.querySelector("[data-analytics]").checked=!!state?.analytics;});banner.querySelector("[data-save]").addEventListener("click",()=>save(banner.querySelector("[data-analytics]").checked));refresh();}
apply(read());mount();
d.addEventListener("click",function(e){const a=e.target.closest?.("a[data-incorporadora]");if(!a||!allowed())return;const brand=a.dataset.incorporadora;if(!["tegra","cyrela"].includes(brand))return;w.dataLayer.push({event:"cmi_select_incorporadora",incorporadora:brand,page_type:"home",destination:brand==="tegra"?"moretegra":"jordanacyrela"});});
w.addEventListener("storage",function(e){if(e.key!==KEY&&e.key!==null)return;const next=read(),old=state;apply(next);refresh();if(old?.analytics&&!next?.analytics){clean();if(started)w.location.reload();}});
w.CMIConsent=Object.freeze({get:()=>state?{...state}:null,signals:()=>flags(state),allowed,open});
})(window,document);
