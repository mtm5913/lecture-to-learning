// Execute the actual reader client in a minimal DOM model. No browser or network.
const test=require('node:test');
const assert=require('node:assert/strict');
const vm=require('node:vm');
const fs=require('node:fs');
const path=require('node:path');
const root=path.resolve(__dirname,'..');
const source=fs.readFileSync(path.join(root,'app/static/reader-review.js'),'utf8');
const sample=JSON.parse(fs.readFileSync(path.join(root,'app/static/reader-sample.json'),'utf8'));
class Element{
 constructor(tag='div',text=''){this.tag=tag;this._text=text;this.children=[];this.value='';this.disabled=false;this.events={};}
 set textContent(v){this._text=String(v);this.children=[];}
 get textContent(){return this._text+this.children.map(c=>c.textContent).join('');}
 append(child){this.children.push(child);}
 replaceChildren(...children){this.children=children;this._text='';}
 add(option){this.children.push(option);}
 addEventListener(name,fn){this.events[name]=fn;}
}
async function client(search='?library=sample_id',responses=[sample]){
 const ids={};
 for(const id of ['source','version','query','materials','summary','refresh','status','mode-title','mode-description','filters','libraryLink','releaseVersion']) ids[id]=new Element();
 ids.filters.elements=[ids.source,ids.version,ids.query,new Element('button'),ids.refresh];
 const calls=[];let cursor=0;
 const context=vm.createContext({URLSearchParams,encodeURIComponent,Map,Set,Array,Error,
  document:{getElementById:id=>ids[id],createElement:tag=>new Element(tag)},location:{search},
  Option:function(text,value){const e=new Element('option',text);e.value=value;return e;},
  fetch:async(url,options)=>{calls.push({url,options});if(url==='/api/version')return {ok:true,json:async()=>({release_id:'test-release',integrity_ok:true,runtime_fingerprint:'abcdef123456'})};
   const item=responses[Math.min(cursor++,responses.length-1)];
   if(item instanceof Error)throw item;
   if(item?.http)return {ok:false,status:item.http,json:async()=>({error:'not found'})};
   return {ok:true,json:async()=>structuredClone(item)};
  }});
 vm.runInContext(source,context);
 await new Promise(resolve=>setImmediate(resolve));
 return {ids,calls,context,load:()=>vm.runInContext('load()',context),filter:()=>ids.filters.events.submit({preventDefault(){}})};
}
function countClass(node,name){return (node.className===name?1:0)+node.children.reduce((n,c)=>n+countClass(c,name),0);}
test('live library loads anonymously with same-origin evidence',async()=>{
 const c=await client();assert.match(c.ids.summary.textContent,/1 material\(s\), \d+ learning/);
 assert.equal(c.calls[0].url,'/api/library/sample_id');assert.ok(c.calls.every(call=>call.options.credentials==='omit'));
 assert.equal(c.ids.libraryLink.href,'/library/sample_id?source='+sample.items[0].source);assert.match(c.ids.releaseVersion.textContent,/verified runtime/);
});
test('failed reload and Apply filters cannot revive old material; recovery works',async()=>{
 const c=await client('?library=sample_id',[sample,new Error('Network unavailable'),{items:[]}]);
 assert.equal(c.ids.materials.children.length,1);await c.load();
 assert.equal(vm.runInContext('record',c.context),null);assert.equal(c.ids.query.disabled,true);
 c.filter();assert.equal(c.ids.materials.children.length,0);await c.load();
 assert.match(c.ids.summary.textContent,/0 material/);assert.equal(c.ids.query.disabled,false);
});
test('malformed response after assignment also clears record and disables filters',async()=>{
 const c=await client('?library=sample_id',[sample,{items:[{source:'bad',version:1,content:{not:'an array'}}]}]);
 await c.load();assert.equal(vm.runInContext('record',c.context),null);c.filter();assert.equal(c.ids.materials.children.length,0);assert.equal(c.ids.query.disabled,true);
});
test('question prompts render separately and participate in search',async()=>{
 const questions=structuredClone(sample.items[0]);questions.format='questions';questions.id='questions';
 questions.content.forEach(c=>c.question='Explain this passage in your own words');
 const c=await client('?library=sample_id',[{items:[sample.items[0],questions]}]);
 assert.equal(countClass(c.ids.materials,'question'),sample.items[0].content.length);
 c.ids.query.value='Explain this passage in your own words';c.filter();assert.match(c.ids.summary.textContent,/1 material/);
 assert.match(c.ids.materials.textContent,/Answer points/);
});
for(const query of ['?library=bad%21','?library='])test('malformed ID shows error without snapshot: '+query,async()=>{
 const c=await client(query);assert.match(c.ids.status.textContent,/Invalid live-library link/);assert.equal(c.ids.materials.children.length,0);
 assert.ok(c.calls.every(call=>call.url==='/api/version'));
});
test('missing mode is not a silent snapshot',async()=>{
 const c=await client('');assert.match(c.ids.status.textContent,/Choose a live-library/);assert.ok(c.calls.every(call=>call.url==='/api/version'));
});
test('snapshot requires explicit mode and is labeled as historical',async()=>{
 const c=await client('?demo=snapshot');assert.equal(c.calls[0].url,'reader-sample.json');assert.match(c.ids['mode-title'].textContent,/Saved public-output snapshot/);
});
test('unknown live library does not fall back to snapshot',async()=>{
 const c=await client('?library=unknown_id',[{http:404}]);assert.match(c.ids.status.textContent,/HTTP 404/);assert.equal(c.ids.materials.children.length,0);assert.ok(!c.calls.some(call=>call.url==='reader-sample.json'));
});
test('missing duplicate and mismatched passages are flagged',async()=>{
 const c=await client();const item=structuredClone(sample.items[0]);item.content=item.content.slice(0,3);
 item.passages=item.passages.filter(p=>p.pid!==item.content[0].citation);
 const duplicate=item.passages.find(p=>p.pid===item.content[1].citation);item.passages.push({...duplicate});
 item.content[2].kind='extract';item.content[2].text='Changed wording';c.context.fixture=item;
 const out=vm.runInContext('inspect(fixture)',c.context);
 assert.equal(out[0].issue,'Missing source passage');assert.equal(out[1].issue,'Duplicate passage ID');assert.equal(out[2].issue,'Wording differs from cited passage');
});
test('source and version filters exclude other published records',async()=>{
 const b=structuredClone(sample.items[0]);b.source='second_source';b.version=2;b.id='second';
 const c=await client('?library=sample_id',[{items:[sample.items[0],b]}]);
 c.ids.source.value='second_source';c.ids.version.value='2';c.filter();assert.match(c.ids.summary.textContent,/1 material/);
 c.ids.version.value='1';c.filter();assert.match(c.ids.summary.textContent,/0 material/);
});

test('reworded points require meaning review rather than exact-wording equality',async()=>{
 const c=await client();const item=structuredClone(sample.items[0]);item.content[0].kind='learning-point';item.content[0].text='A concise supported point.';c.context.fixture=item;
 const out=vm.runInContext('inspect(fixture)',c.context);assert.equal(out[0].issue,null);assert.equal(out[0].transformed,true);
});
test('multiple lectures stay hidden until one lecture is selected',async()=>{
 const b=structuredClone(sample.items[0]);b.source='second_source';b.title='Another lecture';
 const c=await client('?library=sample_id',[{items:[sample.items[0],b]}]);
 assert.match(c.ids.summary.textContent,/Choose one lecture/);assert.equal(c.ids.materials.children.length,0);
 c.ids.source.value='second_source';c.filter();assert.equal(c.ids.materials.children.length,1);assert.match(c.ids.materials.textContent,/Another lecture/);
});
