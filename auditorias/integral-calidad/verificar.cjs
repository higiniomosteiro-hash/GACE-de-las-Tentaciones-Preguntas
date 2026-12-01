const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto'),{execFileSync}=require('node:child_process');
const root=path.resolve(__dirname,'../..'),queue=JSON.parse(fs.readFileSync(path.join(__dirname,'cola.json'),'utf8'));
const errors=[],bank=new Map(),old=new Map();
const stable=q=>JSON.stringify(Object.fromEntries(Object.entries(q).filter(([k])=>!['question','options','explanation'].includes(k))));
const hash=q=>crypto.createHash('sha256').update(JSON.stringify(q)).digest('hex');
for(const [file,blob] of Object.entries(queue.blobs)){
 const baseline=JSON.parse(execFileSync('git',['cat-file','blob',blob],{cwd:root,maxBuffer:40*1024*1024,encoding:'utf8'})),current=JSON.parse(fs.readFileSync(path.join(root,file),'utf8'));
 if(baseline.length!==current.length)errors.push(file+': longitud alterada');
 current.forEach((q,i)=>{const b=baseline[i];if(!b||stable(q)!==stable(b)||q.options.indexOf(q.answer)!==b.options.indexOf(b.answer))errors.push('identidad o clave alterada: '+q.id);
 if(b&&b.inactive&&JSON.stringify(q)!==JSON.stringify(b))errors.push('inactiva alterada: '+q.id);
 if(bank.has(q.id))errors.push('ID duplicado: '+q.id);bank.set(q.id,q);old.set(q.id,b);
 if(!q.inactive&&(!Array.isArray(q.options)||q.options.length!==4||new Set(q.options).size!==4||q.options.filter(x=>x===q.answer).length!==1))errors.push('opciones inválidas: '+q.id);});
}
let approved=0,blocked=0,reviewed=new Set(),pending=[];
for(const batch of queue.batches){
 const file=path.join(__dirname,'resultados',batch.batch+'.json');
 if(!fs.existsSync(file)){pending.push(...batch.ids);continue;}
 const rows=JSON.parse(fs.readFileSync(file,'utf8'));
 if(!Array.isArray(rows)){errors.push('lote inválido '+batch.batch);continue;}
 const validIds=new Set(batch.ids);
 for(const r of rows){
 if(!validIds.has(r.id)||reviewed.has(r.id)){errors.push('ID duplicado o fuera de lote: '+r.id);continue;}
 reviewed.add(r.id);const q=bank.get(r.id),b=old.get(r.id);
 if(!q||q.inactive||r.huella!==hash(q)){errors.push('huella inválida: '+r.id);continue;}
 if(!['motivo','fuente','revision1','revision2'].every(k=>typeof r[k]==='string'&&r[k].trim().length>=12)||r.revision1.trim()===r.revision2.trim()){errors.push('evidencia insuficiente: '+r.id);continue;}
 const changed=JSON.stringify(q)!==JSON.stringify(b);
 if(r.accion!==(changed?'reescrita':'sin_cambio')){errors.push('acción incoherente: '+r.id);continue;}
 if(r.estado==='aprobada')approved++;else if(r.estado==='bloqueada')blocked++;else errors.push('estado inválido: '+r.id);
 }
 pending.push(...batch.ids.filter(id=>!reviewed.has(id)));
}
const active=[...bank.values()].filter(q=>!q.inactive),queueIds=queue.batches.flatMap(b=>b.ids);
if(active.length!==queue.active||new Set(queueIds).size!==queueIds.length||queueIds.length!==active.length||active.some(q=>!queueIds.includes(q.id)))errors.push('cobertura de cola incorrecta');
const ok=approved===queue.active&&blocked===0&&pending.length===0&&errors.length===0;
console.log(JSON.stringify({total:bank.size,activas:active.length,aprobadas:approved,bloqueadas:blocked,pendientes:pending.length,errores:errors,completa:ok},null,2));
process.exitCode=ok?0:1;
