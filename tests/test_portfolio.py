"""Unit tests verifying zero-JS output, HTML escaping, and static build integrity."""

from pathlib import Path
import tempfile
import unittest

from build import build_site
from portfolio.data import PORTFOLIO
from portfolio.render import render_not_found, render_portfolio


class PortfolioRenderTests(unittest.TestCase):
    def test_zero_javascript_in_output(self) -> None:
        html = render_portfolio()
        self.assertNotIn("<script", html.lower())
        self.assertNotIn("javascript:", html.lower())
        self.assertNotIn("onclick=", html.lower())

    def test_contains_resume_content_and_project_links(self) -> None:
        html = render_portfolio()
        self.assertIn("Chethan N Shetty", html)
        self.assertIn("chethannagraj78@gmail.com", html)
        self.assertIn('src="profile.jpg"', html)
        self.assertIn("hero-phrase-one", html)
        self.assertIn("AI SYSTEMS", html)
        self.assertIn("PYTHON BUILT", html)
        self.assertIn("LLM WORKFLOWS", html)
        self.assertIn("DATA TO DECISIONS", html)
        self.assertIn("Python &amp; LLM Systems", html)
        self.assertNotIn('aria-label="Full Stack Developer"', html)
        for project in PORTFOLIO.projects:
            self.assertIn(project.title, html)
            self.assertIn(project.github_url, html)

    def test_html_escaping_prevents_injection(self) -> None:
        custom = PORTFOLIO.__class__(
            **{
                **PORTFOLIO.__dict__,
                "name": "<script>alert(1)</script>",
            }
        )
        html = render_portfolio(data=custom)
        self.assertNotIn("<script>alert(1)</script>", html)
        self.assertIn("&lt;script&gt;alert(1)&lt;/script&gt;", html)

    def test_not_found_page_has_no_script(self) -> None:
        html = render_not_found()
        self.assertIn("404", html)
        self.assertNotIn("<script", html.lower())

    def test_build_site_writes_expected_files(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            out = build_site(Path(tmp) / "dist")
            self.assertTrue((out / "index.html").is_file())
            self.assertTrue((out / "404.html").is_file())
            self.assertTrue((out / "styles.css").is_file())
            self.assertTrue((out / "profile.jpg").is_file())
            self.assertTrue((out / ".nojekyll").is_file())
            index_text = (out / "index.html").read_text(encoding="utf-8")
            self.assertIn("Resort AI Assistant", index_text)


if __name__ == "__main__":
    unittest.main()
