// Control heurístico reproducible. No equivale a una auditoría jurídica o semántica.
const fs = require('node:fs');
const path = require('node:path');
const root = path.join(__dirname,'..');
const files = ['questions-v7-candidate.json','defensor-v7-audit.json'];
const bank = files.flatMap(f=>JSON.parse(fs.readFileSync(path.join(root,f),'utf8')));
const active = bank.filter(q=>!q.inactive);
const norm = s=>String(s).toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'');
const date = /\b\d{1,2}\s+de\s+(enero|febrero|marzo|abril|mayo|junio|julio|agosto|septiembre|octubre|noviembre|diciembre)\b/i;
const warnings = [];
const errors = [];
for(const q of active){
  if(!Array.isArray(q.options)||q.options.length!==4||new Set(q.options).size!==4||q.options.filter(o=>o===q.answer).length!==1){errors.push({id:q.id,reason:'opciones o clave inválidas'});continue;}
  const a=String(q.answer), w=q.options.filter(x=>x!==q.answer).map(String), r=[];
  if(a.length>=35&&a.length>2*Math.max(...w.map(x=>x.length)))r.push('longitud extrema');
  if(date.test(a)&&w.every(x=>!date.test(x)))r.push('fecha completa solo en la correcta');
  if(/^[a-záéíóúñ]{5,}$/i.test(a)&&new RegExp('\\b'+norm(a)+'s?\\b').test(norm(q.question)))r.push('palabra de respuesta en enunciado');
  if(w.some(x=>/inspectores de Hacienda|partidos políticos|el alcalde de Madrid|por sorteo entre ciudadanos|el banco central/i.test(x)))r.push('distractor a inspeccionar');
  if(r.length)warnings.push({id:q.id,reason:r,question:q.question,options:q.options,answer:q.answer,reference:q.reference});
}
if(new Set(bank.map(q=>q.id)).size!==bank.length)errors.push({reason:'IDs duplicados'});
const q1447=bank.find(q=>q.id===1447),q2584=bank.find(q=>q.id===2584),q3014=bank.find(q=>q.id===3014);
if(!q1447||/m[eé]ritos/i.test(q1447.question))errors.push({id:1447,reason:'regresión: respuesta anticipada'});
if(!q2584||!q2584.options.every(o=>date.test(o)))errors.push({id:2584,reason:'regresión: formatos de fecha desiguales'});
if(!q3014||q3014.options.some(o=>/inspectores de Hacienda|partidos políticos/i.test(o)))errors.push({id:3014,reason:'regresión: distractores disparatados'});
console.log(JSON.stringify({total:bank.length,active:active.length,errors,warnings},null,2));
if(errors.length)process.exitCode=1;
