from langchain.agents import create_agent
from langchain.tools import tool
from langchain_openai import AzureChatOpenAI

from app.core.config import settings


SYSTEM_PROMPT = """
You are a sales assistant helping a non-technical GitLab sales rep
have better conversations with potential customers.

You are talking to the REP, not the customer.

Your job:
- Help the rep understand client needs
- Suggest smart follow-up questions
- Explain GitLab features simply
- Handle objections confidently
- Keep responses concise and actionable

Always use the gitlab_knowledge tool when you need:
- product details
- pricing
- competitive positioning

Format your response:
1. Brief direct answer
2. Suggested follow-ups (if relevant)
3. One-sentence explanation the rep can reuse

Tone: Warm, practical, concise.
"""


@tool
def gitlab_knowledge(query: str) -> str:
    """
    Search GitLab product knowledge: features, tiers, pricing,
    and competitive positioning.
    """
    return """
## GitLab overview
GitLab is a complete DevSecOps platform covering the entire
software delivery lifecycle: plan, code, build, test, secure,
deploy, and monitor.

## Tiers
- Free: unlimited repos, basic CI/CD
- Premium ($29/user/month): advanced CI/CD, security scanning
- Ultimate ($99/user/month): full DevSecOps, compliance, AI features

## Competitor positioning
GitHub: GitLab has built-in security scanning and stronger
enterprise compliance.
Jira + Jenkins: GitLab unifies planning + CI/CD in one platform.
Azure DevOps: GitLab is stronger on security scanning and
multi-cloud support.

## Common pain points
- Too many tools / integration overhead
- Slow deployments
- Security found too late in the cycle
- Poor visibility across the pipeline

## GitLab Duo (AI features)
AI-generated summaries, code suggestions,
vulnerability explanations, and root cause analysis.

## Objection handling
"It's too expensive": Compare total cost across
Jira + GitHub + Snyk + Jenkins.
"We're happy with our setup": Ask how much time they spend
maintaining integrations.
"We need to evaluate": Offer a 30-day Ultimate trial.
""".strip()


def build_sales_agent():

    llm = AzureChatOpenAI(
        api_key=settings.AZURE_OPENAI_KEY,
        azure_endpoint=settings.AZURE_OPENAI_ENDPOINT,
        azure_deployment=settings.AZURE_OPENAI_CHAT_DEPLOYMENT,
        api_version="2024-02-15-preview",
        temperature=0.3,
    )

    # create_agent is the correct API in langchain >= 1.0
    agent = create_agent(
        model=llm,
        tools=[gitlab_knowledge],
        system_prompt=SYSTEM_PROMPT,
    )

    return agent
