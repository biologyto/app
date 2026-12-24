const {TwaManifest,TwaGenerator,ConsoleLog}=require('@bubblewrap/core');
const m=new TwaManifest(JSON.parse(require('fs').readFileSync('twa.json','utf8')));
const e=m.validate();if(e){console.error(e);process.exit(1)}
new TwaGenerator().createTwaProject('proyecto',m,new ConsoleLog('twa')).catch(x=>{console.error(x);process.exit(1)});
