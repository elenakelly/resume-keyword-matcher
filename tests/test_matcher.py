from src.matcher import tokenize, load_terms, score

def test_tokenize_handles_hash_plus():
    txt = "C#, C++, PyTorch, TensorFlow"
    toks = tokenize(txt)
    assert "c#" in toks and "c++" in toks and "pytorch" in toks and "tensorflow" in toks

def test_load_terms_dedup(tmp_path):
    p = tmp_path / "terms.txt"
    p.write_text("python\npython\npytorch", encoding="utf-8")
    terms = load_terms(str(p))
    assert terms == ["python", "pytorch"]

def test_score_basic():
    jd = "We need Python, PyTorch, and Docker experience."
    hits, misses, coverage = score(jd, ["python", "pytorch", "docker", "kubernetes"])
    assert hits == {"python":1, "pytorch":1, "docker":1}
    assert "kubernetes" in misses
    assert 0 < coverage < 1
