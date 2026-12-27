const fs=require('fs'),si=require('simple-icons');
const path=require('path');
const OUT=path.join(__dirname,'..','assets')+path.sep;
const get=s=>{const i=Object.values(si).find(x=>x&&x.slug===s);if(!i)throw new Error('missing '+s);return i};
const T={dark:{bg:'#0B0F19',tile:'#121A2B',line:'#25324A',text:'#E8EEF9',mute:'#93A4C3',k:['#8BCB6A','#6AACFF','#F5B041','#B39DFF','#93A4C3'],sheen:.07},
light:{bg:'#F8FAFC',tile:'#FFFFFF',line:'#D5DEEA',text:'#0F172A',mute:'#52627A',k:['#3F7D1F','#1D63D8','#B45309','#6D45D9','#52627A'],sheen:.55}};
const FONT="-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,Helvetica,Arial,sans-serif";
// brand colour, nudged when it would vanish on the background
function colour(hex,m){const n=parseInt(hex,16),r=n>>16,g=n>>8&255,b=n&255,l=(.299*r+.587*g+.114*b)/255;
 const mix=(t,a)=>'#'+[r,g,b].map(v=>Math.round(v+(t-v)*a).toString(16).padStart(2,'0')).join('');
 if(m==='dark'&&l<.45)return l<.12?'#E8EEF9':mix(255,.4); if(m==='light'&&l>.65)return mix(0,.4); return '#'+hex}
// simple line icons for concepts that have no brand mark
const G={rest:'M4 8h15m-4-4 4 4-4 4M20 16H5m4-4-4 4 4 4',nodes:'M12 7v4m0 0-5 5m5-5 5 5M12 7a2 2 0 1 0 0-4 2 2 0 0 0 0 4ZM6 20a2 2 0 1 0 0-4 2 2 0 0 0 0 4Zm12 0a2 2 0 1 0 0-4 2 2 0 0 0 0 4Z',
 plug:'M9 3v5m6-5v5M7 8h10v3a5 5 0 0 1-10 0V8Zm5 8v5',doc:'M6 3h8l4 4v4M14 3v4h4M6 3v18h5M16 19a3 3 0 1 0 0-6 3 3 0 0 0 0 6Zm2-1 3 3'};
const rows=[
['BACKEND',[['Java','openjdk'],['Spring Boot','springboot'],['Node.js','nodedotjs'],['Express','express'],['REST APIs','~rest'],['JWT','jsonwebtokens'],['Python','python']]],
['FRONTEND',[['React','react'],['TypeScript','typescript'],['JavaScript','javascript'],['Tailwind CSS','tailwindcss'],['Vite','vite'],['React Native','react']]],
['DATA',[['PostgreSQL','postgresql'],['MongoDB','mongodb'],['Firestore','firebase'],['Flyway','flyway']]],
['AI',[['Gemini API','googlegemini'],['LLM APIs','~plug'],['Multi-LLM','~nodes'],['Spring AI','spring',1],['RAG','~doc',1]]],
['TOOLS',[['Git','git'],['GitHub','github'],['Docker','docker'],['Postman','postman'],['Maven','apachemaven'],['Cloudinary','cloudinary'],['Vercel','vercel']]]];
const wide={'i':.3,'l':.3,'j':.3,'t':.4,'f':.35,'r':.42,' ':.3,'.':.3,'I':.3,'M':.9,'m':.9,'W':.95,'w':.8};
const tw=s=>[...s].reduce((a,c)=>a+(wide[c]??(/[A-Z]/.test(c)?.7:.56)),0)*13.5;
const still='@media (prefers-reduced-motion:reduce){*{animation:none!important}.fx{display:none}}';
for(const [m,t] of Object.entries(T)){
 let s='',n=0,H=48+rows.length*54+22;
 rows.forEach(([name,items],r)=>{const y=24+r*54;let x=128;
  s+=`<text x="28" y="${y+25}" font-size="11.5" font-weight="700" letter-spacing="2.2" fill="${t.k[r]}">${name}</text>`;
  for(const [label,slug,learn] of items){const w=Math.ceil(tw(label))+46;
   let ic; if(slug[0]==='~') ic=`<path d="${G[slug.slice(1)]}" fill="none" stroke="${t.k[r]}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>`;
   else{const i=get(slug);ic=`<path d="${i.path}" fill="${colour(i.hex,m)}"/>`}
   s+=`<g class="c" style="animation-delay:${(n++*.04).toFixed(2)}s"><rect x="${x}" y="${y}" width="${w}" height="40" rx="11" fill="${learn?'none':t.tile}" stroke="${learn?t.k[r]:t.line}"${learn?' stroke-dasharray="4 4"':''}/><g transform="translate(${x+12} ${y+11}) scale(.75)">${ic}</g><text x="${x+37}" y="${y+25}" font-size="13.5" font-weight="500" fill="${t.text}">${label}</text></g>`;
   x+=w+8}
  if(x-8>868)throw new Error(name+' too wide '+x)});
 s+=`<g transform="translate(128 ${H-22})"><rect width="18" height="10" rx="3" fill="none" stroke="${t.mute}" stroke-dasharray="3 3"/><text x="26" y="9" font-size="11" fill="${t.mute}">Dashed = currently learning</text></g>`;
 const label=rows.map(([k,i])=>k+': '+i.map(a=>a[0]+(a[2]?' (learning)':'')).join(', ')).join('; ');
 fs.writeFileSync(OUT+`stack-${m}.svg`,`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 ${H}" font-family="${FONT}" role="img" aria-label="${label}">
<style>.c{animation:in .6s cubic-bezier(.2,.7,.2,1) both}@keyframes in{from{opacity:0;transform:translateY(8px)}}.fx{animation:sw 8s ease-in-out infinite}@keyframes sw{0%,55%{transform:translateX(-260px)}100%{transform:translateX(980px)}}${still}</style>
<defs><linearGradient id="g"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity="${t.sheen}"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient><clipPath id="c"><rect width="880" height="${H}" rx="18"/></clipPath></defs>
<g clip-path="url(#c)"><rect width="880" height="${H}" fill="${t.bg}"/>${s}<rect class="fx" width="200" height="${H}" fill="url(#g)"/></g>
<rect x=".5" y=".5" width="879" height="${H-1}" rx="17.5" fill="none" stroke="${t.line}"/></svg>`);

 // sponsor card
 const heart=get('githubsponsors').path, pink=m==='dark'?'#F472B6':'#BF3989';
 const cols=[['Hosting &amp; tools','Running and shipping One Go Bus',t.k[0]],['Learning','Spring Boot, cloud and GenAI',t.k[1]],['Open source','Better features and documentation',t.k[2]]]
  .map(([h,d,c],i)=>{const x=48+i*270;return `<g class="up" style="animation-delay:${.15+i*.12}s"><rect x="${x}" y="164" width="24" height="3" rx="1.5" fill="${c}"/><text x="${x}" y="193" font-size="15" font-weight="650" fill="${t.text}">${h}</text><text x="${x}" y="214" font-size="12.5" fill="${t.mute}">${d}</text></g>`}).join('');
 fs.writeFileSync(OUT+`sponsor-${m}.svg`,`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 244" font-family="${FONT}" role="img" aria-label="Support my work on GitHub Sponsors: hosting and tools, learning, and open source.">
<style>.up{animation:up .7s ease-out both}@keyframes up{from{opacity:0;transform:translateY(8px)}}
.orb{animation:orb 9s ease-in-out infinite}@keyframes orb{50%{transform:translate(-60px,24px)}}
.edge{stroke-dasharray:14 86;animation:edge 7s linear infinite}@keyframes edge{to{stroke-dashoffset:-100}}
.sh{animation:sh 4.5s ease-in-out infinite}@keyframes sh{0%,60%{transform:translateX(-90px)}100%{transform:translateX(260px)}}
.hb{transform-box:fill-box;transform-origin:center;animation:hb 2.4s ease-in-out infinite}@keyframes hb{12%{transform:scale(1.18)}24%{transform:scale(1)}36%{transform:scale(1.1)}50%{transform:scale(1)}}
${still}</style>
<defs><radialGradient id="o"><stop offset="0" stop-color="${pink}" stop-opacity="${m==='dark'?.2:.13}"/><stop offset="1" stop-color="${pink}" stop-opacity="0"/></radialGradient>
<linearGradient id="b" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#C2367F"/><stop offset="1" stop-color="#7C4DDB"/></linearGradient>
<linearGradient id="s"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".3"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<clipPath id="c"><rect width="880" height="244" rx="20"/></clipPath><clipPath id="p"><rect x="612" y="58" width="220" height="48" rx="24"/></clipPath></defs>
<g clip-path="url(#c)"><rect width="880" height="244" fill="${t.bg}"/><ellipse class="orb" cx="740" cy="50" rx="260" ry="190" fill="url(#o)"/></g>
<rect x=".75" y=".75" width="878.5" height="242.5" rx="19.25" fill="none" stroke="${t.line}"/>
<rect class="fx edge" x=".75" y=".75" width="878.5" height="242.5" rx="19.25" fill="none" stroke="${pink}" stroke-width="1.5" pathLength="100"/>
<text x="48" y="52" font-size="11.5" font-weight="700" letter-spacing="2.4" fill="${pink}">GITHUB SPONSORS</text>
<text x="48" y="92" font-size="30" font-weight="800" letter-spacing="-.6" fill="${t.text}">Back the next build</text>
<text x="48" y="120" font-size="15" fill="${t.mute}">Help me build One Go Bus and keep learning in the open.</text>
<rect x="612" y="58" width="220" height="48" rx="24" fill="url(#b)"/>
<g clip-path="url(#p)"><rect class="fx sh" x="612" y="58" width="70" height="48" fill="url(#s)"/></g>
<g transform="translate(643 73)"><g class="hb"><g transform="scale(.75)"><path d="${heart}" fill="#fff"/></g></g></g>
<text x="670" y="87.5" font-size="15" font-weight="650" fill="#fff" textLength="132" lengthAdjust="spacingAndGlyphs">Sponsor my work</text>
<path d="M48 144H832" stroke="${t.line}"/>${cols}</svg>`);
}
console.log('built');
