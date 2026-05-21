RETRIEVAL_KEYWORDS = [
    # Pricing / cost
    "pricing",
    "price",
    "cost",
    "how much",
    "expensive",
    "cheap",
    "tier",
    "plan",
    "subscription",
    "license",
    # Product / features
    "feature",
    "features",
    "does it",
    "can it",
    "support",
    "capability",
    "capabilities",
    "integration",
    "integrations",
    # Security / compliance
    "security",
    "compliance",
    "soc",
    "gdpr",
    "hipaa",
    "audit",
    "permission",
    "role",
    # Comparison / competition
    "compare",
    "comparison",
    "vs",
    "versus",
    "better than",
    "difference",
    "github",
    "jira",
    "jenkins",
    "azure devops",
    "bitbucket",
    # Documentation / onboarding
    "documentation",
    "docs",
    "how do i",
    "how to",
    "setup",
    "install",
    "migrate",
    "migration",
    "onboard",
    # GitLab-specific
    "duo",
    "ci/cd",
    "pipeline",
    "devops",
    "devsecops",
    "trial",
    "demo",
    "objection",
]


class QueryRouter:

    def should_use_rag(
        self,
        query: str,
    ) -> bool:
        query_lower = query.lower()
        return any(
            keyword in query_lower
            for keyword in RETRIEVAL_KEYWORDS
        )
