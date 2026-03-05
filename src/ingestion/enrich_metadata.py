import os
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from src.db.models import Paper
from pydantic import BaseModel, Field
from typing import List
from dotenv import load_dotenv

from src.db.session import get_db

load_dotenv()

API_KEY = os.getenv("OPENAI_API_KEY")
MODEL   = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

# ── 1. Define the structure you want back ────────────────────────────────────
class PaperAnalysis(BaseModel):
    problem     : str       = Field(description="The core problem the paper addresses")
    method      : str       = Field(description="The method or approach proposed")
    results     : str       = Field(description="Key results and metrics")
    claims      : List[str] = Field(description="Main claims made by the authors")
    limitations : List[str] = Field(description="Limitations acknowledged in the paper")
    future_work : List[str] = Field(description="Future work suggested by the authors")


# ── 2. Setup model, parser, prompt ───────────────────────────────────────────
model  = ChatOpenAI(model=MODEL, temperature=0, api_key=API_KEY)
parser = JsonOutputParser(pydantic_object=PaperAnalysis)

template = ChatPromptTemplate.from_template("""
You are a research paper analyst.
Read the following paper and extract structured information.

Return a JSON object with these exact fields:
- problem:     the core problem the paper addresses (string)
- method:      the method or approach proposed (string)
- results:     key results and metrics (string)
- claims:      list of main claims made by the authors (list of strings)
- limitations: list of limitations acknowledged (list of strings)
- future_work: list of future work suggested (list of strings)

Paper:
{full_text}

{format_instructions}
""")


# ── 3. Build the chain ───────────────────────────────────────────────────────
chain = template | model | parser


# ── 4. Run on all unanalyzed papers ──────────────────────────────────────────
def analyze_papers():
    with get_db() as db:
        papers = db.query(Paper).all()

        for paper in papers:
            print(f"\n📄 Analyzing: {paper.file_name}")

            result = chain.invoke({
                "full_text"           : paper.full_text,
                "format_instructions" : parser.get_format_instructions()
            })

            # save back to DB
            db.query(Paper).filter(Paper.id == paper.id).update({
                "claims"     : str(result["claims"]),
                "limitations": str(result["limitations"]),
                "future_work": str(result["future_work"]),
                "problem"    : str(result["problem"]),
                "method"     : str(result["method"]),
                "results"    : str(result["results"])
            })
            db.commit()

            print(f"✅ Done: {paper.file_name}")
            print(f"   problem    : {result['problem']}")
            print(f"   method     : {result['method']}")
            print(f"   results    : {result['results']}")
            print(f"   claims     : {result['claims']}")
            print(f"   limitations: {result['limitations']}")
            print(f"   future_work: {result['future_work']}")


if __name__ == "__main__":
    analyze_papers()
