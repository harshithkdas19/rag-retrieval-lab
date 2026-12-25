const avg=values=>values.reduce((a,b)=>a+b,0)/values.length;
const $=id=>document.getElementById(id);
const mode='retrieval';
$('source').href='https://github.com/harshithkdas19/rag-retrieval-lab';
function setup(name,desc,controls,note){
  document.title=name+' · Harshith K Das';
  $('title').textContent=name;
  $('tag').textContent=mode==='retrieval'?'SEARCH QUALITY   /   12 SYNTHETIC CASES':'CAPITAL BIKESHARE   /   WASHINGTON, DC';
  $('intro').textContent=desc;
  $('filters').innerHTML=controls;
  $('notes').innerHTML=note;
}
function select(id,label,opts){
  return '<label>'+label+'<select id="'+id+'">'+opts.map(o=>'<option>'+o+'</option>').join('')+'</select></label>';
}
function metrics(items){
  $('metrics').innerHTML=items.map(([k,v])=>'<article>'+k+'<strong>'+v+'</strong></article>').join('');
}
function retrieval(){
  const w=+$('weight').value,rows=lab.results[w];
  $('pct').textContent=w*5+'%';
  const hit=k=>(100*rows.filter(([r])=>r&&r<=k).length/rows.length).toFixed(1)+'%';
  metrics([['Hit @ 1',hit(1)],['Hit @ 3',hit(3)],['Mean reciprocal rank',avg(rows.map(([r])=>r?1/r:0)).toFixed(3)]]);
  $('plot').innerHTML='<h2>Query results</h2><table><tr><th>Question</th><th>Top result</th><th>Word rank</th><th>Blended rank</th></tr>'+rows.map(([r,doc],i)=>'<tr><td>'+lab.cases[i][0]+'</td><td>'+doc+'</td><td>'+(lab.results[0][i][0]||'—')+'</td><td>'+(r||'—')+'</td></tr>').join('')+'</table>';
}
if(mode==='retrieval')setup('How do typos affect search?','Blend word and character TF-IDF scores. Move the slider to see which support queries recover their intended passage.','<label>Character weight <input id="weight" type="range" min="0" max="20" value="10"><b id="pct"></b></label>','Precomputed on 12 synthetic cases. A dash means no overlap with the relevant passage. Ties use the worst rank. Run the Python app for custom CSVs.');
$('filters').oninput=retrieval;
retrieval();

