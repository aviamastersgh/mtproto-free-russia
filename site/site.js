(function(){
var local=!/github\.io$/.test(location.hostname)||navigator.webdriver;
function hit(p,ev){if(local)return;try{var u="COUNTER?p="+encodeURIComponent(p)+"&t="+encodeURIComponent(ev?p:document.title)+(ev?"&e=true":"&r="+encodeURIComponent(document.referrer))+"&rnd="+Math.random().toString(36).slice(2);if(!(navigator.sendBeacon&&navigator.sendBeacon(u)))new Image().src=u}catch(e){}}
hit(location.pathname);
document.addEventListener("click",function(e){var a=e.target.closest("[data-ev]");if(a)hit("ev2-"+a.dataset.ev,1);
var b=e.target.closest(".copy");if(b){var t=b.nextElementSibling.innerText;(navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(function(){b.textContent="Скопировано"},function(){var r=document.createRange();r.selectNodeContents(b.nextElementSibling);var s=getSelection();s.removeAllRanges();s.addRange(r);b.textContent="Выделено, нажмите Ctrl+C"});setTimeout(function(){b.textContent="Скопировать"},2500)}
var c=e.target.closest(".chip");if(c){c.setAttribute("aria-pressed",c.getAttribute("aria-pressed")!=="true");run(c.closest(".filter"))}});
function run(f){var q=f.querySelector("input"),w=(q?q.value:"").trim().toLowerCase().split(/\s+/),on=[].map.call(f.querySelectorAll('.chip[aria-pressed=true]'),function(x){return x.dataset.f}),n=0;
document.querySelectorAll("#"+f.dataset.for+" tbody tr").forEach(function(r){var t=r.textContent.toLowerCase(),g=(r.dataset.tags||"").split(" "),ok=w.every(function(x){return t.indexOf(x)>-1})&&on.every(function(x){return g.indexOf(x)>-1});r.hidden=!ok;n+=ok});var z=f.nextElementSibling;if(z&&z.classList.contains("none"))z.hidden=n>0}
document.querySelectorAll(".filter").forEach(function(f){f.hidden=false;f.addEventListener("input",function(){run(f)})});
})();
