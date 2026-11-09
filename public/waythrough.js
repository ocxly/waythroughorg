(function(){
"use strict";
const root=document.documentElement;
const storageKey="waythrough-reading-preferences-v1";
const motionQuery=window.matchMedia("(prefers-reduced-motion: reduce)");
let settings={theme:"system",font:100,contrast:false,motion:null,spacing:false};
let storageAvailable=true;
try{const saved=JSON.parse(localStorage.getItem(storageKey)||"null");if(saved&&typeof saved==="object"){if(["light","dark","system"].includes(saved.theme))settings.theme=saved.theme;if(Number.isFinite(saved.font))settings.font=Math.min(150,Math.max(100,Math.round(saved.font/10)*10));["contrast","spacing"].forEach(function(key){if(typeof saved[key]==="boolean")settings[key]=saved[key];});if(typeof saved.motion==="boolean")settings.motion=saved.motion;}}catch(error){storageAvailable=false;}
const status=document.getElementById("preference-status"),decrease=document.getElementById("font-decrease"),increase=document.getElementById("font-increase"),contrast=document.getElementById("contrast"),motion=document.getElementById("motion"),spacing=document.getElementById("spacing");
function effectiveMotion(){return motionQuery.matches||settings.motion===true;}
function apply(){if(settings.theme==="system")root.removeAttribute("data-theme");else root.setAttribute("data-theme",settings.theme);root.style.setProperty("--scale",settings.font+"%");root.setAttribute("data-contrast",String(settings.contrast));root.setAttribute("data-motion",String(effectiveMotion()));root.setAttribute("data-spacing",String(settings.spacing));document.querySelectorAll("[data-theme-choice]").forEach(function(button){button.setAttribute("aria-pressed",String(button.dataset.themeChoice===settings.theme));});contrast.setAttribute("aria-pressed",String(settings.contrast));motion.setAttribute("aria-pressed",String(effectiveMotion()));spacing.setAttribute("aria-pressed",String(settings.spacing));document.getElementById("font-value").textContent=settings.font+"%";decrease.disabled=settings.font<=100;increase.disabled=settings.font>=150;}
function persist(message){try{localStorage.setItem(storageKey,JSON.stringify(settings));storageAvailable=true;}catch(error){storageAvailable=false;}status.textContent=message+(storageAvailable?" Saved in this browser.":" Applied for this visit; browser storage is unavailable.");}
document.querySelectorAll(".preferences button").forEach(function(button){button.disabled=false;});
document.querySelectorAll("[data-theme-choice]").forEach(function(button){button.addEventListener("click",function(){settings.theme=button.dataset.themeChoice;apply();persist(settings.theme==="system"?"Following your device theme.":button.textContent+" theme selected.");});});
decrease.addEventListener("click",function(){settings.font=Math.max(100,settings.font-10);apply();persist("Text size "+settings.font+" percent.");});
increase.addEventListener("click",function(){settings.font=Math.min(150,settings.font+10);apply();persist("Text size "+settings.font+" percent.");});
document.getElementById("font-reset").addEventListener("click",function(){settings.font=100;apply();persist("Text size reset to 100 percent.");});
contrast.addEventListener("click",function(){settings.contrast=!settings.contrast;apply();persist("High contrast "+(settings.contrast?"on.":"off."));});
spacing.addEventListener("click",function(){settings.spacing=!settings.spacing;apply();persist("Comfortable spacing "+(settings.spacing?"on.":"off."));});
motion.addEventListener("click",function(){if(motionQuery.matches){status.textContent="Reduced motion stays on to respect your device preference. This page has no animated background.";return;}settings.motion=!effectiveMotion();apply();persist("Reduced motion "+(effectiveMotion()?"on.":"off. The page still has no decorative animation."));});
if(motionQuery.addEventListener)motionQuery.addEventListener("change",function(){apply();status.textContent="Motion preference updated to respect your device settings.";});
document.querySelectorAll('a[href^="#"]').forEach(function(anchor){anchor.addEventListener("click",function(){const target=document.getElementById(anchor.getAttribute("href").slice(1));if(target){if(!target.hasAttribute("tabindex"))target.setAttribute("tabindex","-1");target.focus({preventScroll:true});}});});
apply();if(!storageAvailable)status.textContent="Reading controls are ready. Browser storage is unavailable; changes apply for this visit.";
})();
