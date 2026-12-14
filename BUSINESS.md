# Business note: AI Course Assistant

**Recommendation: yes for a supervised pilot, no for an unsupervised customer launch.**

## 1. Who is it for?

The primary learners are employees taking company-funded online courses who need quick answers about access dates, certificates, quiz rules, and help channels. Mentors answer discussion questions within two working days, so learners working evenings or weekends may otherwise wait or abandon a course. The L&D manager benefits when employees receive a reliable immediate answer and spend less time blocked. Kintric benefits when mentors spend less time repeating guide information and more time on difficult learner needs.

## 2. Is it good enough?

Not yet for unsupervised use. The fixed offline test currently scores 22/22, including 14 answerable questions and 8 intentional refusals. Unit tests score 24/24. Those results are useful, but 22 questions are still a small test set. The rule-of-three upper estimate suggests the measured 0% failure rate supports an error rate of about 13% or lower, which is not enough evidence for a launch. I would want at least 200 real and rephrased learner questions, including mixed-language and typo-heavy cases, before changing that view.

The worst mistake is a confident wrong answer about a deadline, pass mark, certificate, or access period. Such an answer can make a learner miss a resubmission or extension window and damage trust. A needless refusal only costs a few minutes. The system therefore accepts more refusals and uses the guide text as fallback instead of guessing.

Before pilot, the minimum release targets are zero wrong answers on deadlines, certificates, and pass marks; at least 90% correctness on answerable questions; at least 98% declines on uncovered questions; and a full rerun whenever the guide or model changes.

## 3. What does it cost?

This is a rough estimate, not a measured Kintric invoice. I assume 700 input tokens and 80 output tokens per answer, plus a small-model price of $0.15 per million input tokens and $0.60 per million output tokens. The model cost is approximately $0.00015 per answer:

- Input: 700 / 1,000,000 x $0.15 = $0.000105
- Output: 80 / 1,000,000 x $0.60 = $0.000048
- Total: about $0.000153

For comparison, assume a 3-minute human response at a fully loaded cost of $12 per hour: $0.60 per answer. The model path is roughly 4,000 times cheaper than this conservative manual estimate, although prices or token counts could differ. Local Ollama makes model-call cost effectively zero after hardware and operating cost. The larger cost is still engineering, evaluation, monitoring, and keeping the guide current.

## 4. What happens when it is wrong?

Each answer cites a guide section, and the interface provides a human Help option. Before production, logs should contain only the question, answer, section, timestamp, and anonymous thumbs-up/down value, without names or emails. Staff should review all serious mistakes, every thumbs-down, a 5% random sample, and every declined question each week. Every confirmed failure should become a regression test.

If a deadline or certificate answer is wrong, the topic should immediately switch to decline-and-handoff. A feature flag should disable the assistant entirely, and access dates should remain in deterministic code rather than model-generated text.

## 5. What next?

**Week 1:** collect real support questions and write at least 200 held-out cases. Test prompt injection, spelling mistakes, mixed-language questions, and ambiguous partial matches. Compare Gemini CLI and a small local model on accuracy, refusal behaviour, latency, and cost. This is the first priority because real evidence is required to make a launch decision.

**Week 2:** add authenticated enrolment-date lookup, anonymous feedback, and human handoff. Pilot with one friendly customer and about 50 learners, with a human reviewing logs during operating hours. Advance to a broader launch only if the 90% and 98% targets are met consistently and no critical wrong answer is observed.
