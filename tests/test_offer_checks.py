"""Keep automated checks separate from customer link attribution."""
from copy import deepcopy
from html import escape
import json
import unittest
from unittest.mock import patch
from urllib.request import Request

from scripts import growth_monitor as monitor


class OfferChecks(unittest.TestCase):
    def setUp(self):
        self.cfg = deepcopy(monitor.SiteConfig.load(monitor.ROOT))
        info = self.cfg.monetization["products"]["csv-change-desk"]
        self.cfg.monetization["products"] = {"csv-change-desk":info}
        self.route = self.cfg.abs_url("/go/buy-csv-change-desk/")
        self.store = "https://dev-do.dev/tools/csv-change-desk/"
        self.target = info["live_url"]
        self.offer = {
            "@type":"Offer", "priceCurrency":"KRW", "price":4990,
            "url":"https://9342836683147.gumroad.com/l/gskcsc",
            "availability":"https://schema.org/InStock"
        }

    def inspect(self, *, stale=False, status=200, malformed=False):
        def fetch(url):
            if url == self.route:
                href = escape(self.target)
                script = json.dumps("stale" if stale else self.target)
                return 200, f'content="0;url={href}" href="{href}" location.replace({script})'
            self.assertEqual(url,self.store)
            data = json.dumps({"@type":"Product","offers":self.offer})
            if malformed:
                data = "{"
            return status, f'<script type="application/ld+json">{data}</script>'
        checks, errors = {}, []
        with patch.object(monitor, "_fetch", side_effect=fetch):
            count = monitor._offer_checks(self.cfg, checks, errors)
        return count, checks, errors

    def test_reads_only_owned_pages(self):
        self.assertEqual(self.inspect(), (1,{self.route:200,self.store:200},[]))

    def test_published_slug_may_include_catalog_id(self):
        product = self.cfg.monetization["products"]["csv-change-desk"]
        product["store_slug"] = "csv-change-desk-gskcsc"
        self.store = "https://dev-do.dev/tools/csv-change-desk-gskcsc/"
        self.assertEqual(self.inspect(), (1,{self.route:200,self.store:200},[]))
        product["store_slug"] = "../other"
        self.assertEqual(self.inspect()[1], {})

    def test_stale_link_and_bad_response_are_not_sales_or_successes(self):
        for kwargs in [{"stale":True}, {"status":404}, {"malformed":True}]:
            count,_,errors = self.inspect(**kwargs)
            self.assertEqual((count,len(errors)),(0,1))

    def test_wrong_offer_fails_closed(self):
        for field, bad in (("price",4991), ("url",self.target+"/wrong"),
                           ("priceCurrency","USD"), ("availability","https://schema.org/OutOfStock")):
            with self.subTest(field), patch.dict(self.offer,{field:bad}):
                self.assertEqual(self.inspect()[0],0)

    def test_unlisted_and_misrouted_offers_make_no_requests(self):
        with patch.object(monitor, "_fetch", side_effect=AssertionError("unexpected probe")):
            item = self.cfg.monetization["products"]["csv-change-desk"]
            item["live"] = False
            errors = []
            self.assertEqual(monitor._offer_checks(self.cfg,{},errors),0)
            self.assertEqual(errors,[])
            item["live"] = True
            item["live_url"] = "https://example.invalid"
            self.assertEqual(monitor._offer_checks(self.cfg,{},errors),0)
            self.assertEqual(len(errors),1)

    def test_direct_requests_and_redirects_cannot_open_campaign_links(self):
        with patch.object(monitor.urllib.request,"build_opener") as opener:
            for url in (self.target,self.target.partition("?")[0],self.store+"?utm_source=check",
                        "https://dev-do.dev.example.invalid/tools/",self.store.replace("https:","http:")):
                self.assertEqual(monitor._fetch(url),(0,""))
            opener.assert_not_called()
        self.assertIsNone(monitor._NoRedirect().redirect_request(Request(self.route),None,302,
                                                                 "",{},self.target))
