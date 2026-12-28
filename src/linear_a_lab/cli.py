from __future__ import annotations
import argparse, json
from pathlib import Path
from .core import analyze_documents, load_documents, write_report

DEFAULT_PATTERNS=["A-TA-I-*301-WA-JA","JA-SA-SA-RA-ME","A-SA-SA-RA-ME","U-NA-KA-NA-SI","U-NA-RU-KA-NA-TI","I-PI-NA-MA","SI-RU-TE","JA-DI-KI-TU","I-JA"]

def main():
    parser=argparse.ArgumentParser(description="Exploratory Linear A corpus analysis")
    sub=parser.add_subparsers(dest="command",required=True)
    p=sub.add_parser("analyze"); p.add_argument("input",type=Path); p.add_argument("--out",type=Path,default=Path("results/latest"))
    p.add_argument("--patterns",nargs="*",default=DEFAULT_PATTERNS); args=parser.parse_args()
    if args.command=="analyze":
        result=analyze_documents(load_documents(args.input),args.patterns); write_report(result,args.out)
        print(json.dumps({"documents":result["counts"]["document_records"],"tokens":result["counts"]["token_records"],"output":str(args.out)}))

if __name__=="__main__": main()
