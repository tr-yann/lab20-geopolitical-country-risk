from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def test_repository_readme_is_a_bilingual_language_index():
    index = (ROOT / "README.md").read_text(encoding="utf-8")
    english = (ROOT / "README.en.md").read_text(encoding="utf-8")
    french = (ROOT / "README.fr.md").read_text(encoding="utf-8")

    assert "README.en.md" in index
    assert "README.fr.md" in index
    assert len(english.strip()) > 300
    assert len(french.strip()) > 300
    assert "English" in english
    assert any(term in french.casefold() for term in ("français", "francaise", "laboratoire"))


def test_combined_documents_contain_both_language_sections():
    documents = sorted((ROOT / "docs").glob("*.en-fr.md"))
    assert documents, "At least one combined bilingual document is required"

    for path in documents:
        content = path.read_text(encoding="utf-8").casefold()
        assert "english" in content, f"Missing English section in {path.name}"
        assert any(term in content for term in ("français", "francais", "french")), (
            f"Missing French section in {path.name}"
        )


def test_markdown_filenames_follow_the_language_suffix_standard():
    legacy = [
        path.relative_to(ROOT).as_posix()
        for path in ROOT.rglob("*.md")
        if re.search(r"_(?:en|fr|en_fr|en-fr)\.md$", path.name, re.I)
    ]
    assert not legacy, f"Legacy language suffixes remain: {legacy}"
