import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { runInNewContext } from "node:vm";

const read = file => readFileSync(new URL(file, import.meta.url), "utf8");
const script = read("../engine/assets.py").match(/APP_JS = r"""([\s\S]*?)"""/)[1];
const pricing = read("../config/pricing-2026.json");

for (const lang of ["en", "ko"]) {
  const nodes = new Map();
  const element = () => ({
    value:"", children:[], dataset:{}, classList:{toggle(){}},
    addEventListener(event, fn) { this[event] = fn; },
    append(...children) { this.children.push(...children); },
    replaceChildren() { this.children.length = 0; },
  });
  function select(key) {
    if (!nodes.has(key)) nodes.set(key, element());
    return nodes.get(key);
  }
  const calc = { dataset:{lang}, querySelector:select };
  const document = {
    getElementById: () => ({textContent:pricing}),
    querySelectorAll: key => key === '[data-calc="prompt-tokens"]' ? [calc] : [],
    createElement: tag => tag === "a" ? {click(){}, remove(){}} : element(),
    body:{appendChild(){}},
  };
  const field = name => select('[name="' + name + '"]');
  const prompt = field("prompt_text"), note = field("handoff_text");
  const rows = select("[data-out-lines]").children;
  const turn = field("turns"), currency = field("currency");
  const costs = () => rows[0].children[1].textContent;
  const save = select("[data-save-note]"), example = select("[data-sample-prompt]");
  const update = (el, value) => { el.value = value; el.input(); };
  currency.value = "USD";
  turn.value = "1";
  let downloaded, copied;
  runInNewContext(script, {
    Blob, URL:{createObjectURL(blob){ downloaded = blob; return "blob:test"; }},
    document, window:{}, localStorage:{getItem(){}}, setTimeout(){},
    navigator:{webdriver:true, clipboard:{writeText(t){ copied = t; }}},
  });
  assert.equal(rows.length, 0);
  assert.equal(save.disabled, true);
  example.dataset = { samplePrompt:"x".repeat(380), sampleNote:"한".repeat(17) };
  example.click();
  assert.equal(rows.length, 12);
  assert.equal(select("[data-out-tokens]").textContent, "~100 → ~10");
  assert.equal(costs(), "$0.00001 → $0.000001");
  update(turn, "100");
  assert.equal(costs(), "$0.001 → $0.0001");
  update(currency, "KRW");
  assert.equal(costs(), "₩1.4 → ₩0.14");
  update(prompt, "private");
  update(note, "Only the short note\n<script>text</script>");
  example.click();
  assert.equal(prompt.value, "private");
  assert.match(select("[data-out-verdict]").textContent, /more tokens|증가/);
  save.click();
  assert.equal(await downloaded.text(), note.value);
  select("[data-download-handoff]").click();
  assert.equal((await downloaded.text()).match(/^## /gm).length, 4);
  assert.doesNotMatch(await downloaded.text(), /private|script|2026/);
  await select("[data-copy-receipt]").click();
  assert.doesNotMatch(copied, /private|script/);
  assert.equal(copied.split("\n").length, 14);
  update(note, "private");
  assert.match(select("[data-out-verdict]").textContent, /Same|같아요/);
  update(note, " ");
  assert.equal(save.disabled, true);
  assert.match(costs(), /→ —$/);
  update(prompt, "");
  assert.equal(rows.length, 0);
  assert.equal(select("[data-download-png]").disabled, true);
}
