from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import dataclass
import json
from pathlib import Path
import re
import unicodedata
from typing import Any

DASHES = str.maketrans({"–":"-","—":"-","−":"-","‐":"-","‑":"-"})
BRACKET_RE = re.compile(r"[\[\]]")
ALPHABETIC_GROUP_RE = re.compile(r"^[A-Z]+[₀₁₂₃₄₅₆₇₈₉]?$")

@dataclass(frozen=True)
class WordToken:
    document_id: str
    site: str | None
    support: str | None
    position: int
    raw: str
    comparison_form: str
    reading: str | None
    reading_confidence: str | None
    has_editorial_brackets: bool
    has_question_mark: bool
    has_underdot: bool
    has_ellipsis: bool
    has_special_sign: bool
    has_logogram_separator: bool
    is_single_sign: bool
    is_strict_alphabetic_multisign_string: bool

@dataclass(frozen=True)
class Document:
    document_id: str
    site: str | None
    support: str | None
    document_confidence: str | None
    tokens: tuple[WordToken, ...]

def comparison_form(raw: str) -> str:
    text=unicodedata.normalize("NFKC",raw).translate(DASHES).strip().upper()
    return re.sub(r"\s+","",BRACKET_RE.sub("",text))

def _strict_alphabetic_multisign_string(form: str, raw: str) -> bool:
    """String-shape filter only; does not identify syllabograms or CV syllables."""
    if any(x in raw for x in ("[","]","?","…","...","̣","◌̣")) or any(x in form for x in ("*","+","/")):
        return False
    parts=form.split("-")
    # The transcription groups are not proved to be phonetic syllables.
    # Some alphabetic labels may be logograms or other non-phonetic notation.
    return len(parts)>=2 and all(ALPHABETIC_GROUP_RE.fullmatch(p) for p in parts)

def _token(doc_id,site,support,pos,word):
    raw=str(word.get("linear_a") or word.get("form") or "")
    form=comparison_form(raw)
    parts=[p for p in form.split("-") if p]
    return WordToken(doc_id,site,support,pos,raw,form,word.get("reading"),word.get("confidence"),
      "[" in raw or "]" in raw,"?" in raw,"̣" in raw or "◌̣" in raw,
      "…" in raw or "..." in raw,"*" in form,"+" in form,len(parts)==1,_strict_alphabetic_multisign_string(form,raw))

def load_documents(path: str | Path) -> list[Document]:
    payload=json.loads(Path(path).read_text(encoding="utf-8"))
    records=payload.get("translations") or payload.get("records") or payload
    docs=[]
    for doc_id,rec in records.items():
        if not isinstance(rec,dict): continue
        words=rec.get("words")
        if not isinstance(words,list):
            vals=rec.get("transliteratedWords") or []
            words=[{"linear_a":str(x)} for x in vals if x not in (None,"\n","")]
        tokens=tuple(_token(str(doc_id),rec.get("site"),rec.get("support"),i,w)
          for i,w in enumerate(words) if isinstance(w,dict) and (w.get("linear_a") or w.get("form")))
        docs.append(Document(str(doc_id),rec.get("site"),rec.get("support"),rec.get("confidence"),tokens))
    return docs

def analyze_documents(documents: list[Document], target_patterns: list[str] | None=None) -> dict[str,Any]:
    tokens=[t for d in documents for t in d.tokens]
    forms=defaultdict(list)
    for t in tokens: forms[t.comparison_form].append(t)
    form_rows=[]
    for form,occ in forms.items():
        form_rows.append({"form":form,"token_count":len(occ),"document_count":len({x.document_id for x in occ}),
          "sites":sorted({x.site for x in occ if x.site}),"raw_variants":sorted({x.raw for x in occ}),
          "restored_occurrences":sum(x.has_editorial_brackets for x in occ),
          "uncertain_occurrences":sum(x.has_question_mark or x.has_underdot or x.has_ellipsis for x in occ)})
    form_rows.sort(key=lambda x:(-x["token_count"],x["form"]))
    endings=defaultdict(list); stems=defaultdict(set)
    for t in tokens:
        if t.is_strict_alphabetic_multisign_string:
            p=t.comparison_form.split("-"); endings[p[-1]].append(t); stems[p[-1]].add("-".join(p[:-1]))
    ending_rows=[{"ending":e,"token_count":len(v),"document_count":len({x.document_id for x in v}),
      "site_count":len({x.site for x in v if x.site}),"distinct_stems":len(stems[e]),
      "documents":sorted({x.document_id for x in v})} for e,v in endings.items()]
    ending_rows.sort(key=lambda x:(-x["token_count"],x["ending"]))
    pattern_rows=[]
    for p in target_patterns or []:
        key=comparison_form(p); exact=[x for x in tokens if x.comparison_form==key]
        starts=[x for x in tokens if x.comparison_form.startswith(key)]
        pattern_rows.append({"pattern":p,"comparison_key":key,"exact_token_count":len(exact),
          "exact_document_count":len({x.document_id for x in exact}),"prefix_family_token_count":len(starts),
          "prefix_family_document_count":len({x.document_id for x in starts}),
          "documents":sorted({x.document_id for x in starts})})
    a=[x for x in tokens if "*301" in x.comparison_form]
    standalone=[x for x in a if x.comparison_form=="*301"]; embedded=[x for x in a if x.comparison_form!="*301"]
    by_support=defaultdict(list)
    for x in a: by_support[x.support or "[unknown]"].append(x)
    adj=Counter(); adjdocs=defaultdict(set)
    for d in documents:
        seq=[x.comparison_form for x in d.tokens]
        for l,r in zip(seq,seq[1:]): adj[(l,r)]+=1; adjdocs[(l,r)].add(d.document_id)
    quality={"editorial_bracket_occurrences":sum(x.has_editorial_brackets for x in tokens),
      "question_mark_occurrences":sum(x.has_question_mark for x in tokens),
      "underdot_occurrences":sum(x.has_underdot for x in tokens),"ellipsis_occurrences":sum(x.has_ellipsis for x in tokens),
      "tokens_with_special_sign":sum(x.has_special_sign for x in tokens),
      "tokens_with_logogram_separator":sum(x.has_logogram_separator for x in tokens),
      "single_sign_tokens":sum(x.is_single_sign for x in tokens),
      "strict_alphabetic_multisign_strings":sum(x.is_strict_alphabetic_multisign_string for x in tokens),
      "tokens_without_reading":sum(x.reading is None for x in tokens)}
    return {"schema_version":1,"analysis_policy":{"primary_field":"linear_a","glosses_and_translations_used":False,
      "raw_transcriptions_preserved":True,"square_brackets_removed_only_in_comparison_key":True,
      "question_marks_and_ellipsis_preserved":True,"inferential_claims":"none; descriptive statistics only"},
      "counts":{"document_records":len(documents),"token_records":len(tokens),
      "unique_comparison_forms":len(forms),"unique_document_sites":len({d.site for d in documents if d.site})},
      "quality":quality,"a301":{"token_count":len(a),"document_count":len({x.document_id for x in a}),
      "standalone_token_count":len(standalone),"standalone_document_count":len({x.document_id for x in standalone}),
      "compound_token_count":len(embedded),"compound_document_count":len({x.document_id for x in embedded}),
      "by_support":{s:{"token_count":len(v),"document_count":len({x.document_id for x in v}),
      "standalone_token_count":sum(x.comparison_form=="*301" for x in v)} for s,v in sorted(by_support.items())}},
      "top_forms":form_rows[:100],"ending_candidates":ending_rows,"target_patterns":pattern_rows,
      "adjacent_word_pairs":[{"left":l,"right":r,"token_count":n,"document_count":len(adjdocs[(l,r)])}
      for (l,r),n in adj.most_common(100)]}

def write_report(result: dict[str,Any], output_dir: str | Path) -> None:
    out=Path(output_dir); out.mkdir(parents=True,exist_ok=True)
    (out/"analysis.json").write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    lines=["# Linear A exploratory analysis","",f"- Document records: **{result['counts']['document_records']}**",
      f"- Token records: **{result['counts']['token_records']}**",
      f"- Unique comparison forms: **{result['counts']['unique_comparison_forms']}**",
      f"- Strict alphabetic multi-sign strings: **{result['quality']['strict_alphabetic_multisign_strings']}**","",
      "> Descriptive statistics only; no translation or language-family claim.","",
      "## Most frequent forms","","| Form | Tokens | Documents |","|---|---:|---:|"]
    for x in result["top_forms"][:25]: lines.append(f"| `{x['form']}` | {x['token_count']} | {x['document_count']} |")
    lines += ["","## Candidate endings","","| Ending | Tokens | Documents | Sites | Distinct stems |","|---|---:|---:|---:|---:|"]
    for x in result["ending_candidates"][:25]: lines.append(f"| -{x['ending']} | {x['token_count']} | {x['document_count']} | {x['site_count']} | {x['distinct_stems']} |")
    (out/"REPORT.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
