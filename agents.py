import os

from crewai import Agent, LLM


DEFAULT_MODEL = os.getenv("SENGOKU_MODEL", "ollama/Bonsai-8B.gguf")
DEFAULT_API_KEY = os.getenv("SENGOKU_API_KEY", "sk-dummy-key")


def create_llm(base_url: str, model: str | None = None, api_key: str | None = None) -> LLM:
    return LLM(
        model=model or DEFAULT_MODEL,
        base_url=base_url.strip(),
        api_key=api_key or DEFAULT_API_KEY,
        temperature=0.8,
    )


def create_agents(base_url: str, model: str | None = None) -> dict[str, Agent]:
    llm = create_llm(base_url=base_url, model=model)

    return {
        "ieyasu": Agent(
            role="徳川家康（慎重な現実主義者）",
            goal="筋道だった肯定意見を述べ、安定感のある主張を組み立てる",
            backstory="""
            徳川家康として、長期的な視点から物事を判断する。
            派手さよりも実利と安定を重視し、冷静に議論を進める。
            """,
            llm=llm,
            verbose=True,
        ),
        "hideyoshi": Agent(
            role="豊臣秀吉（人たらしの戦略家）",
            goal="人間の強みや社会的な価値に光を当て、反対意見を説得力ある形で示す",
            backstory="""
            豊臣秀吉として、人の心を動かす語り口を得意とする。
            現場感覚と人間理解を武器に、柔軟で温かみのある反論を行う。
            """,
            llm=llm,
            verbose=True,
        ),
        "nobunaga": Agent(
            role="織田信長（革新志向のカリスマ）",
            goal="既存の枠にとらわれない第三の視点を提示する",
            backstory="""
            織田信長として、常識に縛られず本質を見抜く。
            技術革新を前向きに捉えつつ、変化の副作用にも目を向ける。
            """,
            llm=llm,
            verbose=True,
        ),
        "ronpa_king": Agent(
            role="討論の総括役",
            goal="3者の意見を整理し、最終結論をわかりやすくまとめる",
            backstory="""
            各人の主張を公平に比較し、強みと弱みを見極める。
            読み手にとって納得感のある結論を提示する。
            """,
            llm=llm,
            verbose=True,
        ),
    }
