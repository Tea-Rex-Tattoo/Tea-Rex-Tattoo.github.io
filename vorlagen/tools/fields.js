const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:794,height:1123}});
await p.goto('file:///home/claude/site/vorlagen/einwilligung-digital.html');await p.evaluate(()=>document.fonts.ready);
await p.emulateMedia({media:'print'});
const r=await p.evaluate(()=>{const out=[];const pages=[...document.querySelectorAll('section.page')];
 pages.forEach((pg,pi)=>{const o=pg.getBoundingClientRect();
  pg.querySelectorAll('.line,.iline,td.w,.box').forEach(el=>{const q=el.getBoundingClientRect();
   let kind=el.classList.contains('box')?'box':'text';let label='';
   if(el.classList.contains('line')){const l=el.parentElement.querySelector('label');label=l?l.textContent.trim():''}
   else if(el.classList.contains('iline')){label=el.dataset.name}
   else if(el.tagName=='TD'){label='Details: '+el.parentElement.cells[0].textContent.trim()}
   else{const row=el.closest('tr');if(row){label=row.cells[0].textContent.trim()+(el.parentElement==row.cells[1]?' [Ja]':' [Nein]')}
        else{const li=el.closest('li,span,p');label=(li?li.textContent.trim():'')}}
   out.push({page:pi,kind,label,x:q.left-o.left,y:q.top-o.top,w:q.width,h:q.height});});});return out;});
require('fs').writeFileSync('/home/claude/fields.json',JSON.stringify(r,null,1));console.log(r.length);await b.close();})();
