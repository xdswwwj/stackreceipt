"""CSV Lite offers a local preview appropriate for the detected problem."""
import argparse
import contextlib
import io
import shutil
import tempfile
import subprocess
import unittest
from pathlib import Path

from engine.assets import APP_JS
from engine.config import SiteConfig
from engine.templates import render_calculator_widget


class CSVHandoff(unittest.TestCase):
    def test_stock_example_is_localized_and_only_links_to_our_live_listing(self):
        cfg = SiteConfig.load(Path(__file__).resolve().parents[1])
        desk = cfg.monetization["products"]["csv-change-desk"]
        for lang, suffix in (("en", ""), ("ko", "-ko")):
            page = render_calculator_widget("csv-diff-lite", cfg, lang)
            self.assertIn("data-removed-example hidden", page)
            self.assertIn(f'href="https://dev-do.dev/tools/guides/compare-csv-stock-by-sku-video{suffix}/"', page)
            self.assertIn("TENT-04", page)
            self.assertIn(desk["price_label_" + lang], page)
        desk["live"] = False
        self.assertNotIn("data-removed-example",render_calculator_widget("csv-diff-lite", cfg, "en"))

    def test_cli_excluded_fields_do_not_leak_in_additions(self):
        from stackreceipt_cli.cli import _cmd_csv
        with tempfile.TemporaryDirectory() as directory:
            a, b, out = (Path(directory) / name for name in ("a.csv","b.csv","out.csv"))
            a.write_text("sku,value,updated\nA,15,old\n",encoding="utf-8")
            b.write_text("sku,value,updated\nA,15,new\nB,27,private_date\n",encoding="utf-8")
            args = argparse.Namespace(old_csv=a,new_csv=b,key="sku",ignore="updated",output=out)
            with contextlib.redirect_stdout(io.StringIO()) as output:
                self.assertEqual(_cmd_csv(args),0)
            for text in (out.read_text(encoding="utf-8-sig"),output.getvalue()):
                self.assertIn("27",text)
                self.assertNotIn("private_date",text)
                self.assertNotIn("updated",text)
                self.assertNotIn("EDIT",text)

    def test_localized_live_preview_only(self):
        cfg = SiteConfig.load(Path(__file__).resolve().parents[1])
        desk = cfg.monetization["products"]["csv-change-desk"]
        for lang, query in (("en", ""), ("ko", "?lang=ko")):
            html = render_calculator_widget("csv-diff-lite", cfg, lang)
            self.assertIn("data-csv-handoff hidden", html)
            self.assertIn(f'href="https://dev-do.dev/tools/csv-change-desk/{query}#preview"', html)
            self.assertIn('target="_blank" rel="noopener"', html)
            for text in ("20,000", "128", "5 MB", "5개" if lang == "ko" else "first five"):
                self.assertIn(text, html)
            self.assertNotIn("gumroad.com", html)
        desk["live"] = False
        self.assertNotIn("data-csv-handoff", render_calculator_widget("csv-diff-lite", cfg, "ko"))

    def test_duplicate_review_requires_published_product(self):
        cfg = SiteConfig.load()
        products = cfg.monetization["products"]
        products.pop("row-keeper", None)
        self.assertNotIn("data-duplicate-handoff", render_calculator_widget("csv-diff-lite", cfg, "en"))
        base = "https://dev-do.dev/tools/row-keeper-cojxk/"
        products["row-keeper"] = {
            "live": True, "live_url": "https://9342836683147.gumroad.com/l/cojxk",
            "demo_url": base + "#check", "demo_url_ko": base + "?lang=ko#check",
            "demo_en": "Review one file", "demo_ko": "파일 한 개 확인",
        }
        for lang, label in (("en", "Review one file"), ("ko", "파일 한 개 확인")):
            html = render_calculator_widget("csv-diff-lite", cfg, lang)
            self.assertIn("data-duplicate-handoff hidden", html)
            dest = base + ("?lang=ko" if lang == "ko" else "") + "#check"
            self.assertIn(f'href="{dest}" target="_blank" rel="noopener">{label}</a>', html)
            self.assertIn("500,000", html)
            self.assertNotIn("gumroad.com", html)
        for field in ("live", "live_url", "demo_url"):
            previous = products["row-keeper"].pop(field)
            self.assertNotIn("data-duplicate-handoff", render_calculator_widget("csv-diff-lite", cfg, "en"))
            products["row-keeper"][field] = previous

    @unittest.skipUnless(shutil.which("node"), "requires Node.js")
    def test_denied_storage_does_not_prevent_widget_or_theme(self):
        js = r"""
const assert = require("node:assert/strict");
let theme, toggle, widgetInitialized = false;
const document = {
  documentElement:{setAttribute(_,v){theme=v;}, getAttribute(){return theme;}},
  getElementById:()=>({textContent:"{}"}),
  querySelectorAll(s){
    if (s === "[data-theme-toggle]") return [{addEventListener(_,fn){toggle=fn;}}];
    if (s === '[data-calc="csv-diff"]') widgetInitialized = true;
    return [];
  }
};
require("node:vm").runInNewContext(require("node:fs").readFileSync(0, "utf8"), {
  document, navigator:{}, window:{matchMedia:()=>({matches:true})},
  get localStorage(){throw new Error("Storage disabled");}
});
assert(widgetInitialized);
assert.equal(theme,"dark");
toggle();
assert.equal(theme,"light");
"""
        subprocess.run(["node", "-e", js], input=APP_JS, text=True, check=True, timeout=10)

    @unittest.skipUnless(shutil.which("node"), "requires Node.js")
    def test_boundaries_and_recovery(self):
        # The widget cannot open a tab, upload, or save in this isolated context.
        js = r"""
const assert = require("node:assert/strict");
const source = require("node:fs").readFileSync(0, "utf8");
const nodes = new Map();
function node(s) {
  if (!nodes.has(s)) nodes.set(s, {value:"", dataset:{}, addEventListener(k,fn){this[k]=fn;}});
  return nodes.get(s);
}
const box = {dataset:{lang:"ko"}, querySelector:node};
const document = {
  getElementById: () => ({textContent:"{}"}),
  querySelectorAll: s => s === '[data-calc="csv-diff"]' ? [box] : [],
};
const old = node('[name="csv_old"]'), fresh = node('[name="csv_new"]');
const handoff = node("[data-csv-handoff]"), save = node("[data-download-csv]");
const duplicate = node("[data-duplicate-handoff]"), verdict = node("[data-out-verdict]");
node('[name="key_col"]').value = "sku";
require("node:vm").runInNewContext(source, {
  document, window:{location:{search:""}}, localStorage:{getItem(){}}, navigator:{}, Blob, URLSearchParams
});
function check(a, b, show, valid=false, showDuplicate=false) {
  old.value = a;
  fresh.value = b;
  fresh.input();
  assert.equal(handoff.hidden, !show);
  assert.equal(duplicate.hidden, !showDuplicate);
  assert.equal(save.disabled, !valid);
  assert.equal(old.value, a);
  assert.equal(fresh.value, b);
}
const csv = n => "sku,name\n" + Array.from({length:n}, (_, i) => i + ',"A\nB"').join("\n");
const small = csv(1000), over = csv(1001);
const dups = "sku,qty\n 0001,2\n0001 ,3";
check(dups, small, false, false, true);
assert.match(verdict.textContent, /이전 CSV.*중복.*창고.*옵션/);
assert(!verdict.textContent.includes("0001"));
check(small, dups, false, false, true);
assert.match(verdict.textContent, /새 CSV.*중복/);
check(small, small, false, true);
check("sku,sku\n1,1", small, false);
check("sku,qty\n,1", dups, false);
check("sku,qty\n1", small, false);
check(dups + "\n2", small, false);
check(dups + "\n2,미" + "미".repeat(1666666), small, false);
assert.match(verdict.textContent, /중복.*창고/);
const repeat = (rows, cols) => {
  const header = ["sku", ...Array.from({length:cols-1},(_,i)=>"f"+i)].join(",");
  return header + ("\nA" + ",x".repeat(cols-1)).repeat(rows);
};
check(small, repeat(4999, 100), false, false, true);
check(small, repeat(5000, 100), false);
check(small, repeat(2, 101), false);
check(small, repeat(20000, 2), false, false, true);
check(small, repeat(20001, 2), false);
check(small, small, false, true);
check(over, small, true);
check(small, csv(20000), true);
check(csv(20001), small, false);
check(over, 'sku,name\n0,first\n0,second', false);
check(over + "\n0,duplicate", small, false);
check(over, 'sku,name\n1,한' + '한'.repeat(1_666_666), false);
const wide = n => "sku," + Array.from({length:n-1},(_,i)=>"c"+i).join(",") + "\n1" + ",ok".repeat(n-1);
check(over, wide(128), true);
check(over, wide(129), false);
node('[name="ignore_cols"]').value = "name";
check(over, small, false);
check(small, small, false, true);
"""
        subprocess.run(["node", "-e", js], input=APP_JS, text=True, check=True, timeout=20)
