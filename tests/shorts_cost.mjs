// Real pricing fixtures and the deployed JavaScript, with a tiny DOM for the calculator.
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { runInNewContext } from "node:vm";

const read = rel => readFileSync(new URL(rel, import.meta.url), "utf8");
const script = read("../engine/assets.py").match(/APP_JS = r"""([\s\S]*?)"""/)[1];
const pricing = read("../config/pricing-2026.json");

function test(lang) {
  const nodes = new Map();
  function node() {
    return {children: [], addEventListener(event, fn) { this[event] = fn; },
      replaceChildren(...rows) { this.children = rows; }, append(child) { this.children.push(child); }};
  }
  function select(key) {
    if (!nodes.has(key)) nodes.set(key, node());
    return nodes.get(key);
  }
  const box = {dataset:{lang}, querySelector:select};
  const document = {
    getElementById: () => ({textContent:pricing}), createElement:node,
    querySelectorAll: key => key === '[data-calc="shorts-tco"]' ? [box] : [],
  };
  const field = key => select('[name="' + key + '"]');
  const plan=field("saas_plan"), bill=field("bill"), months=field("months"), currency=field("currency");
  plan.value="opusclip-pro-annual";
  currency.value="USD";
  months.value="1";
  Object.defineProperty(bill, "valueAsNumber", {get:()=>Number(bill.value)});
  Object.defineProperty(bill, "validity", {get:()=>({valid:bill.value !== "" && bill.valueAsNumber >= 0})});
  runInNewContext(script, {
    document, window:{}, localStorage:{getItem(){}}, navigator:{webdriver:true}, setTimeout(){},
  });
  const change = (target, value) => { target.value=String(value); target.input(); };
  const cost = () => select("[data-out-saas]").textContent;
  assert.equal(cost(), "$174.00");
  change(months,12);
  assert.equal(cost(), "$174.00");
  change(months,13);
  assert.equal(cost(), "$348.00");
  change(plan,"capcut-pro-annual");
  assert.equal(cost(), "$359.98");
  change(plan,"opusclip-pro-monthly");
  change(months,2);
  assert.equal(cost(), "$58.00");
  change(bill,0);
  assert.equal(cost(), "$0.00");
  assert.match(select("[data-out-verdict]").textContent, /Your plan|기존 요금제/);
  change(currency,"KRW");
  change(bill,24950);
  assert.equal(cost(), "₩49,900");
  assert.equal(cost(), select("[data-out-local]").textContent);
  assert.match(select("[data-out-verdict]").textContent, /Same cost|같은 금액/);
  change(currency,"USD");
  change(currency,"KRW");
  assert.equal(cost(), "₩49,900");
  for (const bad of ["", -1]) {
    change(bill,bad);
    assert.equal(cost(), "—");
    assert.ok(select("[data-copy-receipt]").disabled);
    assert.ok(select("[data-download-png]").disabled);
  }
  change(bill,5000);
  assert.equal(cost(), "₩10,000");
  assert.equal(select("[data-download-png]").disabled, false);
}
test("en");
test("ko");
console.log("Shorts costs passed");
