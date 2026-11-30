import copy
import json
from pathlib import Path
import shutil
import tempfile
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import current_facts as facts
import search


class CurrentFactTests(unittest.TestCase):
    def test_released_values_are_raw_indexable_quotes_at_the_matching_url(self):
        rows = json.loads(facts.outputs(ROOT)[facts.FACTS_PATH])["facts"]
        for fact in rows:
            ref = fact["source"]
            docs = search.parse_markdown(ROOT/ref["path"])
            self.assertTrue(any(doc.source_url == ref["url"] and ref["quote"] in doc.text for doc in docs), fact["id"])
        facts.sync(ROOT)

    def test_product_value_tracks_owner_window_not_earlier_update(self):
        source = "## 更新记录\n课程需要90小时。\n## 学习投入\n课程需要12小时。实践为主。"
        fetch = lambda text: facts.course_value(text, "学习投入", "课程需要", "sentence")
        self.assertEqual(fetch(source), "课程需要12小时。")
        self.assertEqual(fetch(source.replace("12小时", "8小时")), "课程需要8小时。")
        for bad in (source.replace("学习投入", "已下架"), source+"\n## 学习投入\n课程需要10小时。"):
            with self.assertRaises(ValueError):
                fetch(bad)

    def test_changing_only_public_sales_copy_cannot_override_the_course_owner(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            for name in ("current-fact-routes", "course-pages-policy", "course-fact-owner", "public-career-snapshot"):
                (root/"config").mkdir(exist_ok=True)
                shutil.copy(ROOT/f"config/{name}.json", root/"config")
            shutil.copytree(ROOT/"corpus/course-pages", root/"corpus/course-pages")
            page = root/"corpus/course-pages/ai-builders-2027.md"
            page.write_text(page.read_text().replace("建议总投入约40小时", "建议总投入约95小时"))
            with self.assertRaisesRegex(ValueError,"builders-effort: published wording differs"):
                facts.outputs(root)

    def test_profile_owner_updates_one_relationship_without_importing_personal_fields(self):
        sample = {"career":[{"organization":"Example","role":"Scientist","stability":"durable","private_note":"not public"}],
                  "identity":{"private_note":"not public"}}
        route = {"Example":{"id":"a","facet":"career","subject":"立正","aliases":["立正"],"match_terms":["Example"]}}
        project = lambda: facts.project_profile(json.dumps(sample).encode(), "a"*40, "2026-11-10")
        pin = project()
        self.assertNotIn("private_note", str(pin))
        rows,_ = facts.profile_outputs(pin,route)
        self.assertEqual(rows[0]["scope"],"record")
        sample["career"][0].update(role="Founder", stability="current")
        new,_ = facts.profile_outputs(project(),route)
        self.assertEqual(new[0]["scope"],"current")
        self.assertIn("Founder",new[0]["value"])
        stray = copy.deepcopy(pin)
        stray["career"][0]["private_note"] = "drop me"
        with self.assertRaises(ValueError):
            facts.profile_outputs(stray, route)
