import json
s=open('app.html').read()
d=open('data.js').read().replace("if(typeof module!=='undefined')module.exports=M;","")+open('cands.js').read()
g=open('diag.js').read().replace("if(typeof module!=='undefined')module.exports=D;","")
em=open('es/meta.js').read().replace("if(typeof module!=='undefined')module.exports=EM;","")
er='const ER='+json.dumps(json.load(open('es/raw.json')),ensure_ascii=False)+';'
open('index.html','w').write(s.replace("/*DATA*/",d).replace("/*DIAG*/",g).replace("/*ES*/",em+'\n'+er))
