from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from docx import Document
from docx.shared import Inches
from PIL import Image


REPO = Path(__file__).resolve().parents[1]


def run_script(name: str, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(REPO / "scripts" / name), *args],
        text=True,
        encoding="utf-8",
        capture_output=True,
        check=False,
    )


class SkillScriptTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        root = Path(self.temp.name)
        self.source, self.output, image = root / "source.docx", root / "output.docx", root / "image.png"
        Image.new("RGB", (40, 40), "blue").save(image)
        doc = Document()
        doc.add_heading("摘要", level=1)
        doc.add_paragraph("摘要内容不应修改。")
        doc.add_heading("1 正文", level=1)
        doc.add_paragraph("系统采用 Spring Boot、Docker 和 MySQL，并保留引用[1]与响应时间120ms。")
        paragraph = doc.add_paragraph("图示段落不得直接替换。")
        paragraph.add_run().add_picture(str(image), width=Inches(0.2))
        doc.add_heading("致 谢", level=1)
        doc.add_paragraph("致谢内容不应修改。")
        doc.save(self.source)
        changed = Document(self.source)
        changed.paragraphs[3].text = "系统使用 Spring Boot、Docker 和 MySQL，保留引用与响应时间。"
        changed.save(self.output)

    def tearDown(self) -> None:
        self.temp.cleanup()

    def test_analyze_docx_marks_body_and_objects(self) -> None:
        result = run_script("analyze_docx.py", str(self.source), "--body-start", "1 正文", "--body-end", "致 谢")
        report = json.loads(result.stdout)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(report["body_paragraph_indexes"], [3, 4])
        self.assertEqual(report["embedded_object_paragraph_indexes"], [4])
        self.assertIn("Spring Boot", report["protected_terms"])

    def test_validator_detects_lost_tokens(self) -> None:
        result = run_script("validate_integrity.py", str(self.source), str(self.output), "--body-start", "1 正文", "--body-end", "致 谢")
        report = json.loads(result.stdout)
        self.assertEqual(result.returncode, 1)
        self.assertIn("[1]", report["lost_protected_tokens"])
        self.assertIn("120ms", report["lost_protected_tokens"])

    def test_validator_detects_outside_change(self) -> None:
        changed = Document(self.source)
        changed.paragraphs[1].text = "摘要被错误修改。"
        changed.save(self.output)
        result = run_script("validate_integrity.py", str(self.source), str(self.output), "--body-start", "1 正文", "--body-end", "致 谢")
        report = json.loads(result.stdout)
        self.assertEqual(report["outside_body_changed_indexes"], [1])

    def test_validator_detects_removed_image(self) -> None:
        changed = Document(self.source)
        changed.paragraphs[4].text = "图示段落不得直接替换。"
        changed.save(self.output)
        result = run_script("validate_integrity.py", str(self.source), str(self.output), "--body-start", "1 正文", "--body-end", "致 谢")
        report = json.loads(result.stdout)
        self.assertFalse(report["inline_shapes_preserved"])


if __name__ == "__main__":
    unittest.main()
