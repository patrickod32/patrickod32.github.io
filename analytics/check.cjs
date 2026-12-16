const assert=require('node:assert/strict'),vm=require('node:vm'),fs=require('node:fs');
const loader=fs.readFileSync(__dirname+'/load.js','utf8');
const prefs=fs.readFileSync(__dirname+'/index.html','utf8').split('<script>')[1].split('</script>')[0];
const origin='https://patrickodonnell.ie';
let storage=new Map(), localStorage={getItem:k=>storage.get(k),setItem:(k,v)=>storage.set(k,v),removeItem:k=>storage.delete(k)};
let toggle={style:{}},statusLabel={};
vm.runInNewContext(prefs,{localStorage,document:{getElementById:id=>id==='toggle'?toggle:statusLabel}});
function test(expected,search='',host=origin,store=localStorage){
  const scripts=[],links=[{href:origin+'/index.html#about'},{href:'https://github.com/patrickod32'}];
  const document={links,body:{appendChild:s=>scripts.push(s)},createElement:()=>({setAttribute(k,v){this[k]=v}})};
  vm.runInNewContext(loader,{document,localStorage:store,location:{origin:host,search},URL,URLSearchParams});
  assert.equal(scripts.length,expected);
  if(expected)assert.equal(JSON.parse(scripts[0]['data-cf-beacon']).token.length,32);
  if(search==='?monitor=dot')assert.equal(links[0].href,origin+'/index.html?monitor=dot#about');
  assert.equal(links[1].href,'https://github.com/patrickod32');
}
test(1);test(0,'?monitor=dot');test(1,'?utm_source=chatgpt.com');
toggle.onclick();test(0);toggle.onclick();test(1);
test(0,'','null');test(0,'',origin,{getItem(){throw Error()}});
console.log('Analytics routing and preference checks passed.');
