const t=require('node:test'),a=require('node:assert'),{daily}=require('../app.js');
t('daily: three distinct, equal exposure',()=>{for(const n of [3,4,7,50]){const items=Array.from({length:n},(_,i)=>({id:'p'+i})),seen={};for(let d=0;d<n;d++){const p=daily(items,d);a.equal(new Set(p).size,3);p.forEach(x=>seen[x.id]=(seen[x.id]||0)+1)}a.deepEqual(Object.values(seen),Array(n).fill(3))}});
