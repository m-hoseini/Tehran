/* Run from the project root with Node. No external modules. */
const fs = require("node:fs");
const path = require("node:path");
const assert = require("node:assert/strict");
global.window = global;
const root = path.resolve(__dirname, "..");
const dest = path.join(root, "tmp", "export");
fs.mkdirSync(dest, {recursive:true});
const html=fs.readFileSync(path.join(root, "index.html"),"utf8");
for (const [,file] of html.matchAll(/<script src="(data\/[a-z_-]+\.js)"/g)) {
  require(path.join(root,file));
}
const {serializeCSV} = require("../explore.js");
const datasets = [ ...early, ...census, ...origins, ...series, ...detail, ...work,
  ...provisions, ...appendices, ...comparison, ...(window.owners||[]), ...(window.localwork||[]) ];
const ids = new Set();
const csvRows=[["id","title","عنوان","date","تاریخ","unit","واحد","pages","rows","columns","visual","derived_from","note","یادداشت"]];
for(const d of datasets) {
  assert.match(d.id,/^[a-z0-9-]+$/);
  assert(!ids.has(d.id),d.id);
  ids.add(d.id);
  for(const r of d.rows){
    assert.equal(r.length,d.cols.length+2,d.id);
    assert(r[0]&&r[1],d.id);
    assert(r.slice(2).every(v=>v===null||Number.isFinite(v)),d.id);
  }
  if(d.total)assert.equal(d.total.length,d.cols.length,d.id);
  for (const key of ["sourcePages","codes","geo"]) if(d[key])assert.equal(d.rows.length,d[key].length,d.id);
  if(d.sourcePages)assert(d.sourcePages.every(p=>p>=1&&p<=475),d.id);
  assert(d.pages&&d.note?.every(Boolean)&&d.title?.every(Boolean),d.id);
  for(const k of d.geo||[]) if(k)assert(anchors[k],k);
  for(const c of d.codes||[]) if(c)assert(sectors[c[0]],c);
  fs.writeFileSync(path.join(dest,d.id+".csv"),serializeCSV(d));
  csvRows.push([d.id,...d.title,...d.date,...d.unit,d.pages,d.rows.length,d.cols.length,d.kind,d.derivedFrom||"",...d.note]);
}
fs.writeFileSync(path.join(dest,"catalog.csv"),"\ufeff"+csvRows.map(r=>r.map(v=>'"'+String(v).replaceAll('"','""')+'"').join(",")).join("\r\n"));
fs.writeFileSync(path.join(dest,"archive.json"),JSON.stringify({author:["Sirous Sa’dvandian","سیروس سعدوندیان"],isbn:"964-422-340-3",datasets,anchors,sectors}));
console.log(ids.size,"tables,",datasets.reduce((s,d)=>s+d.rows.length,0),"rows");
