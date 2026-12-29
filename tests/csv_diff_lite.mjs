// Run from the repository root with node tests/csv_diff_lite.mjs. No network or browser needed.
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { runInNewContext } from "node:vm";

const source = readFileSync(new URL("../engine/assets.py", import.meta.url), "utf8");
const script = source.match(/APP_JS = r"""([\s\S]*?)"""/)[1];

function widget(lang = "en") {
  const nodes = {};
  function node(selector) {
    return nodes[selector] ??= {
      value: "", dataset: {},
      addEventListener(event, fn) { this[event] = fn; },
    };
  }
  const box = { dataset: { lang }, querySelector: node };
  const old = node('[name="csv_old"]'), fresh = node('[name="csv_new"]');
  const key = node('[name="key_col"]'), ignore = node('[name="ignore_cols"]');
  const total = node("[data-out-total]"), verdict = node("[data-out-verdict]");
  const lines = node("[data-out-lines]"), table = node("[data-out-tbody]");
  const download = node("[data-download-csv]");
  key.value = "sku";
  old.value = fresh.value = "sku,name\n001,A";
  let blob;
  const document = {
    getElementById: () => ({ textContent: "{}" }),
    querySelectorAll: (s) => s === '[data-calc="csv-diff"]' ? [box] : [],
    createElement: () => ({ click() {}, remove() {} }),
    body: { appendChild() {} },
  };
  runInNewContext(script, {
    document, window: {}, localStorage: { getItem() {} }, navigator: { webdriver: true },
    Blob, URL: { createObjectURL(b) { blob = b; } }, setTimeout() {},
  });
  async function csv() {
    blob = undefined;
    download.click(); // Force the handler even if disabled to catch stale exports.
    return blob && Buffer.from(await blob.arrayBuffer()).toString("utf8");
  }
  function compare(a, b, column = "sku") {
    old.value = a;
    fresh.value = b;
    key.value = column;
    fresh.input();
  }
  async function rejected(reason) {
    assert.match(verdict.textContent, reason);
    assert.equal(table.innerHTML, "");
    assert.equal(lines.innerHTML, "");
    assert.equal(total.textContent, "—");
    assert.equal(download.disabled, true);
    assert.equal(await csv(), undefined);
  }
  return { compare, rejected, ignore, csv, download, lines, table, total, removal: node("[data-removed-example]") };
}

const w = widget();
assert.match(w.lines.innerHTML, /1,000/);
w.ignore.value = "updated";
w.compare('\uFEFFsku,name,updated\r\n001,"A, ""B""",old\r\n1,X,old\r\n5,Y,old\r\n',
          'name,sku,updated\nX,1,new\n"C,\nD",001,new\nZ,6,new');
assert.equal(w.total.textContent, "3 changes");
assert.equal(await w.csv(), '\uFEFFtype,key,column,before,after\r\n' +
  '"EDIT","001","name","A, ""B""","C,\nD"\r\n' +
  '"ADD","6","*","","{""name"":""Z"",""sku"":""6""}"\r\n' +
  '"REMOVE","5","*","exists","deleted"\r\n');
assert.equal(w.removal.hidden, false);
assert.doesNotMatch(w.table.innerHTML, /updated/);
w.compare('sku,name,updated\n01,x,y', 'sku,name,updated\n01,x,z\n02,ok,private_date');
assert.equal(w.removal.hidden, true);
assert.doesNotMatch(await w.csv(), /private_date|updated/);
assert.doesNotMatch(w.table.innerHTML, /private_date|updated/);
w.compare('sku,name\n01,x', 'sku,name\n02,y');
assert.equal(w.removal.hidden, false);
w.compare('sku,name\n01,x', 'sku,name\n02,y\n02,z');
assert.equal(w.removal.hidden, true);
assert.equal(await w.csv(), undefined);

const valid = "sku,name\n001,A";
for (const [bad, reason] of [
  ["", /header/], ["sku,sku\n1,A", /duplicate column/], ["sku,\n1,A", /Blank/],
  ["id,name\n1,A", /missing/], ["sku,name\n ,A", /Blank key/],
  ["sku,name\n1,A\n1,B", /Duplicate key/], ["sku,name\n1", /Column count/],
  ['sku,name\n1,"A', /quoting/], ['sku,name\n1,"A"x', /quoting/],
  ['sku,name\n1,A"B', /quoting/],
]) {
  w.compare(bad, valid);
  await w.rejected(reason);
  w.compare(valid, bad);
  await w.rejected(reason);
}
w.compare(valid, valid, " ");
await w.rejected(/Enter a key/);

const full = "sku,name\n" + Array.from({ length: 1000 }, (_, i) => i + ',"A,\nB"').join("\n");
const over = full + "\n1000,C";
w.compare(full, full);
assert.equal(w.total.textContent, "0 changes");
assert.equal(w.download.disabled, false);
w.compare(over, full);
await w.rejected(/Old CSV.*1,000/);
w.compare(full, over);
await w.rejected(/New CSV.*1,000/);
w.compare("sku,name", full);
assert.equal((await w.csv()).match(/^"ADD"/gm).length, 1000);

w.compare("sku,@name\n=1, -2", "sku,@name\n=1,+3");
assert.match(await w.csv(), /"EDIT","'=1","'@name","' -2","'\+3"/);
w.compare("sku,name\n001,A", "sku,name\n001,<img src=x>");
assert.match(w.table.innerHTML, /&lt;img src=x&gt;/);
assert.doesNotMatch(w.table.innerHTML, /<img/);

const ko = widget("ko");
ko.compare(valid, over);
await ko.rejected(/새 CSV.*1,000행/);
ko.compare(valid, "sku,name\n1,A\n1,B");
await ko.rejected(/중복/);
console.log("CSV Diff Lite passed");
