🛡️ Sentinel Compliance Guard: Interview Deep-Dive (Q&A)
1. Regulatory Context (KYC/AML/GDPR)
Q: Why are these specific rules (KYC/AML/GDPR) critical for a financial system?
A: "In the FinTech industry, compliance is not optional; it's a legal mandate. KYC ensures we aren't onboarding minors or unqualified users. AML detects suspicious patterns like 'Structuring' or 'Smurfing' (splitting large transactions to avoid detection). GDPR ensures that we respect user privacy. Without these automated checks, a firm faces massive fines and reputational damage."

2. Technical Architecture & Scalability
Q: Your system uses a static rules_engine.py. How would you handle a scenario where rules change every week?
A: "For a production environment, I would migrate these hardcoded rules to a Rule Engine Service or a Dynamic Configuration File (JSON/YAML). This would allow the compliance team to update thresholds (like changing the AML limit from $50k to $10k) without needing a developer to change the source code or restart the server."

3. Data Integrity & The Audit Trail
Q: Why is the audit_trail table more important than the app.py dashboard itself?
A: "The dashboard is for real-time monitoring, but the Audit Trail is for legal accountability. In a financial audit, regulators don't care about the UI; they want to see an immutable log of every decision the system made. My implementation ensures that for every 'REJECTED' status, there is a timestamped record explaining exactly which rule was triggered."

4. Handling False Positives
Q: What happens if a legitimate high-net-worth individual is flagged by your AML rule?
A: "This is called a False Positive. My system labels these as 'FLAGGED' rather than 'BANNED'. This triggers a 'Manual Review' workflow. In a real-world scenario, I would add a 'Whitelist' table to the database so that pre-verified users with legitimate high-volume businesses don't trigger the alarm every time."

5. Error Handling & Robustness
Q: How does the system react if the database connection fails during a scan?
A: "Currently, the system uses a try-except flow. However, to make it 'Enterprise Ready', I would implement a Circuit Breaker pattern. If the database is down, the system should 'Fail-Safe'—meaning it should block all transactions until the audit trail can be safely recorded, ensuring no unverified action is ever taken."