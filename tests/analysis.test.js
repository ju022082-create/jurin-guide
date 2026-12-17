const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),A=require('../analysis.js');
const codes=['005930','000660','035420','005380'];
const db=codes.map(c=>A.normalize(JSON.parse(fs.readFileSync(path.join(__dirname,'../data',`${c}_history.json`)))));
const refs=require('./reference.json');
const base={rule:'rise',threshold:3,volume:0,horizon:1,start:'20200102',end:'20261215'};
for(const ds of db){let r=A.calculate([ds],base);for(const group of ['baseline','matches'])for(const key of ['n','up','down','flat','mean','median'])assert.ok(Math.abs(r[group][key]-refs[ds.code][group][key])<1e-9,`${ds.code} ${group} ${key}`);}
for(const rule of Object.keys(A.rules))for(const horizon of [1,3,5,10]){let r=A.calculate(db,{...base,rule,horizon});assert.ok(r.matches.n<=r.baseline.n);assert.equal(r.matches.n,r.matches.up+r.matches.down+r.matches.flat);for(const c of r.cases){const ds=db.find(x=>x.code===c.code);assert.equal(c.endDate,ds.rows[c.i+horizon].d);assert.equal(c.ret,A.pct(ds.rows[c.i+horizon].c,ds.rows[c.i].c));assert.equal(A.match(ds.rows.slice(0,c.i+1),c.i,rule,3),true);}}
let un=A.calculate(db,base),filtered=A.calculate(db,{...base,volume:2});assert.ok(filtered.matches.n<un.matches.n);assert.equal(filtered.baseline.n,un.baseline.n);assert.ok(filtered.cases.every(c=>c.vr>=2));
const zero=A.calculate(db,{...base,threshold:1000});assert.equal(zero.matches.n,0);assert.equal(zero.matches.rate,null);
console.log('PASS: independent Python references for four symbols; 7 rules × 4 horizons, no future data in detection, volume filter and zero-case handling.');console.log('All symbols, +3% day, 1-day horizon:',un.matches,un.baseline);
