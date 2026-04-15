from crewai import Task

from agents import create_agents


def create_debate_tasks(theme: str, base_url: str, model: str | None = None) -> list[Task]:
    agents = create_agents(base_url=base_url, model=model)
    ieyasu = agents["ieyasu"]
    hideyoshi = agents["hideyoshi"]
    nobunaga = agents["nobunaga"]
    ronpa_king = agents["ronpa_king"]

    task_ieyasu = Task(
        description=f"""
        討論テーマ: 「{theme}」

        あなたは徳川家康として、このテーマに対する肯定側の意見を述べてください。
        以下の条件を守って回答してください。
        - 主張と理由をわかりやすく整理すること
        - 極端な表現だけに頼らず、説得力を重視すること
        - 300文字程度でまとめること
        """,
        expected_output="家康としての肯定側の主張文（300文字程度）",
        agent=ieyasu,
    )

    task_hideyoshi = Task(
        description=f"""
        討論テーマ: 「{theme}」

        先に提示された肯定側の主張を踏まえた上で、
        あなたは豊臣秀吉として反対側の意見を述べてください。
        以下の条件を守って回答してください。
        - 相手の主張への反論を含めること
        - 人間らしさや社会面にも触れること
        - 300文字程度でまとめること
        """,
        expected_output="秀吉としての反対側の主張文（300文字程度）",
        agent=hideyoshi,
        context=[task_ieyasu],
    )

    task_nobunaga = Task(
        description=f"""
        討論テーマ: 「{theme}」

        ここまでの肯定側・反対側の主張を踏まえた上で、
        あなたは織田信長として第三の視点から意見を述べてください。
        以下の条件を守って回答してください。
        - どちらか一方に単純に寄り切らないこと
        - 技術革新と社会変化の両面に触れること
        - 300文字程度でまとめること
        """,
        expected_output="信長としての第三の視点の主張文（300文字程度）",
        agent=nobunaga,
        context=[task_ieyasu, task_hideyoshi],
    )

    task_ronpa = Task(
        description=f"""
        討論テーマ: 「{theme}」

        徳川家康、豊臣秀吉、織田信長の3名の意見を読み比べ、
        討論のまとめ役として最終総括を作成してください。

        以下を含めてください。
        1. 各意見の要点
        2. 強みと弱み
        3. 最も説得力があると考える視点
        4. 全体の結論
        """,
        expected_output="討論全体の総括と最終結論",
        agent=ronpa_king,
        context=[task_ieyasu, task_hideyoshi, task_nobunaga],
    )

    return [task_ieyasu, task_hideyoshi, task_nobunaga, task_ronpa]
