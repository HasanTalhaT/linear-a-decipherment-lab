import json
from linear_a_lab.core import analyze_documents, comparison_form, load_documents

def test_comparison_form_keeps_uncertainty_and_removes_only_brackets():
    assert comparison_form("[A-TA]-I-*301-WA-JA")=="A-TA-I-*301-WA-JA"
    assert comparison_form("JA-SA-SA-RA-[ME?]")=="JA-SA-SA-RA-ME?"
    assert comparison_form("A–TA—I")=="A-TA-I"

def test_load_and_analyze_does_not_depend_on_glosses(tmp_path):
    payload={"schema_version":2,"translations":{"DOC1":{"site":"Iouktas","support":"Stone vessel","words":[
      {"linear_a":"A-TA-I-*301-WA-JA","gloss":"invented gloss"},{"linear_a":"JA-SA-SA-RA-[ME]","gloss":"another gloss"},{"linear_a":"*301"}]},
      "DOC2":{"site":"Palaikastro","support":"Stone vessel","words":[{"linear_a":"A-TA-I-*301-WA-JA"},{"linear_a":"SI-RU-TE"}]}}}
    path=tmp_path/"mini.json"; path.write_text(json.dumps(payload),encoding="utf-8")
    result=analyze_documents(load_documents(path),["A-TA-I-*301-WA-JA"])
    assert result["counts"]=={"document_records":2,"token_records":5,"unique_comparison_forms":4,"unique_document_sites":2}
    assert result["a301"]["token_count"]==3 and result["a301"]["standalone_token_count"]==1
    assert result["a301"]["compound_token_count"]==2
    assert result["target_patterns"][0]["exact_document_count"]==2
    assert result["quality"]["editorial_bracket_occurrences"]==1
    assert result["quality"]["strict_alphabetic_multisign_strings"]==1

def test_uncertain_form_not_in_strict_suffix_sample(tmp_path):
    payload={"translations":{"D":{"site":"X","support":"Tablet","words":[{"linear_a":"KU-PA-NA"},{"linear_a":"KU-PA-[NA]"},{"linear_a":"KU-PA-NA?"},{"linear_a":"A-TA-I-*301-WA-JA"}]}}}
    path=tmp_path/"uncertain.json"; path.write_text(json.dumps(payload),encoding="utf-8")
    result=analyze_documents(load_documents(path))
    assert result["quality"]["strict_alphabetic_multisign_strings"]==1
    row=next(x for x in result["ending_candidates"] if x["ending"]=="NA")
    assert row["token_count"]==1

def test_corpus_json_fallback_uses_transliterated_words(tmp_path):
    payload={"REC1":{"site":"Knossos","transliteratedWords":["JA-RA","KI-RO","\n"]}}
    path=tmp_path/"corpus.json"; path.write_text(json.dumps(payload),encoding="utf-8")
    docs=load_documents(path)
    assert len(docs)==1 and [x.raw for x in docs[0].tokens]==["JA-RA","KI-RO"]
