// Run the shipped widget in isolation. Capture the actual downloaded bytes in memory.
import assert from "node:assert/strict";
import {readFileSync} from "node:fs";
import {runInNewContext} from "node:vm";

const source = readFileSync(new URL("../engine/assets.py", import.meta.url), "utf8");
const script = source.match(/APP_JS = r"""([\s\S]*?)"""/)[1];

function widget(lang) {
  const fields = new Map();
  function node() {
    return {
      value:"", checked:false, disabled:false, dataset:{}, innerHTML:"", textContent:"",
      addEventListener(event, fn) { this[event] = fn; },
      append(...children) { this.textContent += children.map(c => c.textContent ?? c).join(""); },
      replaceChildren(...children) { this.textContent = ""; this.append(...children); },
      click() {}, remove() {},
    };
  }
  function select(key) {
    if (!fields.has(key)) fields.set(key, node());
    return fields.get(key);
  }
  const box = {dataset:{lang}, querySelector:select, querySelectorAll:()=>[]};
  const document = {
    getElementById:()=>({textContent:"{}"}), createElement:node, body:{appendChild() {}},
    querySelectorAll:key => key === '[data-calc="srt-checker"]' ? [box] : [],
  };
  const input = select('[name="srt_text"]'), shift = select('[name="shift_ms"]');
  const trim = select('[name="trim_overlap"]'), button = select("[data-download-srt]");
  const health = select("[data-out-health]"), issues = select("[data-out-issues]");
  select('[name="max_chars"]').value = "42";
  shift.value = "0";
  let file;
  runInNewContext(script, {
    document, window:{}, navigator:{webdriver:true}, localStorage:{getItem(){}},
    Blob, TextDecoder, TextEncoder, URL:{createObjectURL(blob){ file = blob; }}, setTimeout(){},
  });
  function load(value, offset=0) {
    input.value = value;
    shift.value = String(offset);
    input.input();
  }
  async function download() {
    file = undefined;
    button.click(); // Even a forced click must not re-export the previous valid file.
    return file && Buffer.from(await file.arrayBuffer()).toString("utf8");
  }
  async function blocked() {
    assert.equal(button.disabled, true);
    assert.doesNotMatch(health.textContent, /CLEAN|통과/i);
    const warning = health.textContent + issues.textContent + issues.innerHTML.replace(/<[^>]*>/g, "");
    assert.match(warning, lang === "ko" ? /[가-힣]/ : /[a-z]/i);
    assert.equal(await download(), undefined);
  }
  function toggle(enabled) {
    trim.checked = enabled;
    (trim.change || trim.input).call(trim);
  }
  return {load, toggle, download, blocked, button, health, fields};
}

const cue = (start, end, text="Hello") => "00:00:" + start + " --> 00:00:" + end + "\n" + text;
const pair = (a,b) => "1\n" + a + "\n\n2\n" + b;
const encoded = raw => "\uFEFF" + raw.replace(/\n/g,"\r\n") + "\r\n";
const valid = "1\n" + cue("00,000","00,400","안녕\nHello");
for (const lang of ["en","ko"]) {
  const w = widget(lang);
  w.load(valid);
  const clean = w.health.textContent;
  assert.equal(w.button.disabled,false);
  assert.equal(await w.download(),encoded(valid));
  const directions = valid + "\nLobby --> Kitchen \u00A0";
  w.load("\n\n" + directions + "\n\n\n");
  assert.equal(await w.download(),encoded(directions));
  w.load(valid.replace("00,400","00,399"));
  assert.notEqual(w.health.textContent, clean);
  const close = pair(cue("00,000","00,150"),cue("00,200","01,100","<img src=x>"));
  w.load(close);
  assert.equal(await w.download(),encoded(close));
  for (const field of w.fields.values()) assert.doesNotMatch(field.innerHTML,/<img\b/i);
  for (const bad of [
    "", "bad", valid + "\n\n2\nbad\nlost", "1\n00:00:00,000 --> 00:00:02,000",
    valid + "\n2\n00:00:02,100 -> 00:00:03,000\nNext",
    valid + "\n2\n00:00:02,100 --> 00:00:03,000\nNext",
    valid.replace("00,400","00,000"), valid.replace("00,400","67,400"),
    valid.replace("00,400","00,400 X1:20 X2:30"),
    pair(cue("02,000","03,000"),cue("00,100","01,000")),
  ]) {
    w.load(bad);
    await w.blocked();
  }
  w.load(valid,-500);
  await w.blocked();
  w.load(valid + "한".repeat(1666667));
  await w.blocked();
  assert.match(w.fields.get("[data-out-issues]").textContent,/5 MB/);
  w.load((valid+"\n\n").repeat(20001));
  await w.blocked();
  assert.match(w.fields.get("[data-out-issues]").textContent,/20,000/);
  w.load(valid,250);
  assert.equal(await w.download(),encoded("1\n"+cue("00,250","00,650","안녕\nHello")));
  const overlap = pair(cue("00,000","00,800"),cue("00,300","01,100","Next"));
  w.load(overlap);
  await w.blocked();
  w.toggle(true);
  assert.equal(w.button.disabled,false);
  assert.equal(await w.download(),encoded(overlap.replace("00,800","00,300")));
  w.toggle(false);
  await w.blocked();
  const picker = w.fields.get('[name="srt_file"]');
  const input = w.fields.get('[name="srt_text"]');
  const resume = w.fields.get("[data-srt-restore]");
  w.load(valid);
  for (const file of [{size:5000001}, new Blob([new Uint8Array([255])]), new Blob([""])]) {
    picker.files = [file];
    await picker.change();
    await w.blocked();
    assert.equal(input.value, valid);
    assert.equal(resume.hidden, false);
    resume.click();
    assert.equal(await w.download(), encoded(valid));
    assert.equal(resume.hidden, true);
  }
  let finish;
  picker.files = [{size:10,arrayBuffer:()=>new Promise(resolve => {finish = resolve;})}];
  const pending = picker.change();
  await w.blocked();
  w.load(close);
  finish(Buffer.from(valid));
  await pending;
  assert.equal(await w.download(),encoded(close));
  w.load(valid,250);
  w.toggle(true);
  picker.files = [new Blob([overlap])];
  await picker.change();
  await w.blocked();
  w.toggle(true);
  assert.equal(await w.download(),encoded(overlap.replace("00,800","00,300")));
}
console.log("SRT checker passed in English and Korean");
