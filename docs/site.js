const get=id=>document.getElementById(id);
const source=get('source'), run=get('run'), out=get('out'), statusLine=get('status');
const sample=[source.value,out.textContent,statusLine.textContent];
let worker, timer;
function stop(){
  clearTimeout(timer); worker?.terminate(); worker=null; run.disabled=false;
}
function failed(){
  stop(); statusLine.textContent='Could not run the demo. Check your connection, try a shorter page or use the local install below.';
}
get('reset').onclick=()=>{stop(); [source.value,out.textContent,statusLine.textContent]=sample};
source.oninput=()=>{
  if(run.disabled)stop();
  out.textContent=''; statusLine.textContent='Ready. Input stays in your browser. Limit 100,000 characters.';
};
run.onclick=()=>{
  if(!source.value.trim()){statusLine.textContent='Paste some HTML first.';source.focus();return}
  statusLine.textContent=worker?'Extracting…':'Loading Python and FolioSift for this browser. This can take a moment…';
  run.disabled=true;out.textContent='';
  try{
    worker ||= new Worker('./worker.js');
    worker.onerror=failed;
    worker.onmessage=({data})=>{
      if(data.error)return failed();
      clearTimeout(timer); run.disabled=false;
      out.textContent=data.text;
      statusLine.textContent=data.text?'Extracted locally with FolioSift 0.4.0.':'No main text found. Try a longer page with visible paragraphs.';
    };
    timer=setTimeout(failed,90000);
    worker.postMessage(source.value);
  }catch{failed()}
};
get('copy').onclick=async()=>{
  try{await navigator.clipboard.writeText('python -m pip install foliosift');get('copy').textContent='Copied';setTimeout(()=>get('copy').textContent='Copy',2000)}
  catch{get('copy').textContent='Select the command to copy'}
};
const select=get('group'), bars=get('bars');
fetch('wcxb.json').then(r=>r.json()).then(({systems})=>{
  const entries=Object.entries(systems);
  for(const [key,v] of Object.entries(entries[0][1].categories)){
    select.add(new Option(key[0].toUpperCase()+key.slice(1)+' ('+v.pages+')',key));
  }
  select.onchange=()=>{
    bars.replaceChildren();
    const values=entries.map(([name,d])=>[name,(select.value==='overall'?d.overall:d.categories[select.value]).f1]);
    for(const [name,score] of values.sort((a,b)=>b[1]-a[1])){
      const row=document.createElement('div');
      row.className=name.startsWith('FolioSift')?'row mine':'row';
      row.innerHTML='<span></span><i><b></b></i><span></span>';
      row.firstChild.textContent=name;
      row.querySelector('b').style.width=score*100+'%';
      row.lastChild.textContent=(score*100).toFixed(2)+'%';bars.append(row);
    }
  };select.onchange();
}).catch(()=>{bars.textContent='See the linked report for the full results.'});
