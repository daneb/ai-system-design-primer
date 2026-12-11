# Flashcard audit, December 2026

The primer has no separate FAQ; its questions and answers are the 261 flashcards at the end of every
page, which also build the Anki deck and the website's card view. Each card was read beside its page
and rated, and the weak ones were rewritten in place.

## Method

Each card was scored 1 to 5 on three criteria:

| Criterion | 5 means |
|---|---|
| **Value** | Tests an idea the reader will use when designing, from this page, and no other card asks the same thing |
| **Quality** | Correct, agrees with the page, self-contained, one clear answer |
| **Length** | One idea in the question; the answer is short enough to recall (about 30 words or fewer) and long enough to stand alone |

A card scoring 3 or less on any criterion, or 4 on quality, was rewritten. Cards slightly over length
(4 on length) were kept when the extra words carry the reasoning; trimming them would cost more than it
saves.

## What was found

The deck was already good: answers averaged 19.5 words, none ran past 35, and every card agreed with
its page. The problems were of three kinds.

- **Duplicates across pages.** The same card appeared on two to four pages: workflow vs agent (four
  times), pass^k (four), the batch API (three), the 200k-token stuffing rule (three), the agent token
  multipliers (three), "why output costs more" and the METR result (twice each). In Anki that means
  reviewing one fact under four headings. Each page now keeps the card it owns, and the others test
  that page's own angle: 3.8 asks about continuous batching instead of repeating 0.2's two phases.
- **Trivia.** Cards that asked for a name or a number instead of an idea: which book calls a pattern
  "reflection", which OWASP ID or EU AI Act article, "what did Anthropic find". They now ask what the
  thing is or why it matters, and keep the name or number in the answer where it helps.
- **Meta cards** about the primer itself (what "S/F" stands for) were reframed around what they tell
  the reader.

Numbers stay on the Numbers page (5.1), which is where a reader goes to learn them.

## Summary

- **33 of 261 cards rewritten**; the rest kept as they were.
- **Mean score 4.83 → 4.96** (mean of the three criteria, out of 5).
- **No question now appears twice in the deck.** Answers average 20.0 words, longest 32.
- **Anki:** a reworded question arrives as a new card, and the old version stays in your collection.
  To clean up, search Anki for an old question from the table below and delete it, or re-import into an
  empty deck.

### The 20 lowest-rated cards before this pass

| Rank | Card | Question (before) | Score |
|---|---|---|---|
| 1 | 33 | What is the difference between a workflow and an agent? | 3.7 |
| 2 | 86 | What does contextual retrieval do, and what did Anthropic report? | 3.7 |
| 3 | 133 | What is OWASP LLM05, and the core mitigation? | 3.7 |
| 4 | 202 | What does pass^k measure, and why does it matter for support agents? | 3.7 |
| 5 | 212 | Why measure developer time with coding agents rather than survey it? | 3.7 |
| 6 | 237 | Why do output tokens cost more than input tokens? | 3.7 |
| 7 | 246 | How does the OWASP Agentic Top 10 relate to the OWASP LLM Top 10? | 3.7 |
| 8 | 248 | What is the FINOS AI Governance Framework? | 3.7 |
| 9 | 3 | What does a section's last_verified date promise? | 4.0 |
| 10 | 26 | Roughly how much more token use do agents and multi-agent systems need than chat, per Anthropic? | 4.0 |
| 11 | 88 | When should you skip RAG and put the corpus in the prompt? | 4.0 |
| 12 | 96 | How do HNSW and IVF differ? | 4.0 |
| 13 | 105 | What are the two phases of generating a response, and what limits each? | 4.0 |
| 14 | 144 | When should you use a batch API? | 4.0 |
| 15 | 154 | What do OpenTelemetry's GenAI semantic conventions provide? | 4.0 |
| 16 | 231 | Roughly how many English words is 1,000 tokens? | 4.0 |
| 17 | 232 | Which halves latency: halving input or halving output tokens? | 4.0 |
| 18 | 233 | What does batch processing cost relative to standard calls? | 4.0 |
| 19 | 236 | Below roughly what corpus size can you skip retrieval and put everything in the prompt? | 4.0 |
| 20 | 243 | What do Anthropic, Google and Microsoft call a fixed sequence of model calls? | 4.0 |

## Every card

V/Q/L = value, quality, length (1–5). Questions are shown as they are now. "Why changed" is empty for
cards kept as they were.

| # | Section | Question | Before V/Q/L | Before | After V/Q/L | After | Why changed |
|---|---|---|---|---|---|---|---|
| 1 | 0 | Which parts of AI system design are stable, and which churn? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 2 | 0 | Why does each section carry a maturity tag? | 3/5/5 | 4.3 | 5/5/5 | 5.0 | Meta trivia about the tag letters |
| 3 | 0 | What does a section's last_verified date tell you as a reader? | 3/4/5 | 4.0 | 5/5/5 | 5.0 | Meta; reworded around what it promises the reader |
| 4 | 0.1 | Roughly how many characters and words is one token of English? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 5 | 0.1 | Why can't you compare models by price per million tokens alone? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 6 | 0.1 | What shares the context window? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 7 | 0.1 | What do temperature and top-p do? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 8 | 0.1 | Why does temperature 0 not guarantee identical answers from a hosted model? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 9 | 0.1 | Why does each turn of a chat cost more than the last? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 10 | 0.2 | What are the two phases of a model call, and what limits each? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 11 | 0.2 | Which phase sets time to first token, and which sets streaming speed? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 12 | 0.2 | What does the KV cache save, and what does it cost? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 13 | 0.2 | Why do output tokens cost more than input tokens? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 14 | 0.2 | How are reasoning tokens billed? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 15 | 0.2 | When should you turn reasoning off? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 16 | 0.3 | Does the model execute a tool? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 17 | 0.3 | What does the model see of a tool? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 18 | 0.3 | How does your code know the model wants a tool run? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 19 | 0.3 | What does a strict structured-output mode guarantee, and what not? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 20 | 0.3 | Why isn't schema validation enough before running a tool call? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 21 | 0.3 | Why do agent loops get more expensive with each step? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 22 | 1 | What are the six steps of the AI system design method? | 4/5/5 | 4.7 | 4/5/5 | 4.7 |  |
| 23 | 1 | Why does the quality bar come before the design in AI systems? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 24 | 1 | What are the four rungs of the complexity ladder? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 25 | 1 | In a retrieval-heavy assistant, which side of the token bill usually dominates, and what follows? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 26 | 1 | What happens to the worked example's $2,700-a-day bill if the assistant becomes an agent? | 3/5/4 | 4.0 | 5/5/5 | 5.0 | Duplicate of the multiplier card in 5.1; now the page's own consequence |
| 27 | 1 | What is the lethal trifecta? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 28 | 2.1 | Which reduces latency more: halving input tokens or halving output tokens? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 29 | 2.1 | What do you optimise first, quality or latency and cost? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 30 | 2.1 | What makes model routing pay off? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 31 | 2.1 | When should you use a batch API? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 32 | 2.1 | Does streaming reduce cost? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 33 | 2.2 | What does autonomy cost? | 3/5/3 | 3.7 | 5/5/5 | 5.0 | Duplicate of the 3.9 definition and 35 words; now tests the trade-off |
| 34 | 2.2 | What default do the major providers agree on when choosing between code, workflows and agents? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 35 | 2.2 | Ten steps that each succeed 95% of the time, all required: end-to-end success? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 36 | 2.2 | What does pass^k measure, and why does it matter for customer-facing agents? | 5/5/4 | 4.7 | 5/5/4 | 4.7 |  |
| 37 | 2.2 | What hybrid fits when only one step needs judgment? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 38 | 2.3 | What is context stuffing? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 39 | 2.3 | Up to roughly what size does Anthropic suggest just putting a knowledge base in the prompt? | 4/5/4 | 4.3 | 4/5/4 | 4.3 |  |
| 40 | 2.3 | Name two reasons to retrieve even when the corpus fits in the window. | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 41 | 2.3 | Why can prompt caching make stuffing more expensive? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 42 | 2.3 | When does stuffing tend to answer better than retrieval? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 43 | 2.3 | What hybrid approach gets close to full-context quality at lower cost? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 44 | 2.4 | What are the three properties in Meta's Agents Rule of Two? | 5/5/4 | 4.7 | 5/5/4 | 4.7 |  |
| 45 | 2.4 | How does the Rule of Two extend Willison's lethal trifecta? | 4/5/5 | 4.7 | 4/5/5 | 4.7 |  |
| 46 | 2.4 | Why is a Markdown renderer a [C] capability? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 47 | 2.4 | What happens to published prompt-injection defences when attackers adapt to them? | 5/5/4 | 4.7 | 5/5/4 | 4.7 |  |
| 48 | 2.4 | In the dual LLM pattern, which model sees untrusted content? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 49 | 2.5 | What does every major provider advise about single vs multi-agent? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 50 | 2.5 | Which kind of task favours multi-agent, and which favours one agent? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 51 | 2.5 | What explains much of a multi-agent system's quality gain? | 3/5/5 | 4.3 | 5/5/5 | 5.0 | Duplicate of 5.5; now the lesson behind the number |
| 52 | 2.5 | Why do unchecked parallel agents do badly? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 53 | 2.5 | Name two good reasons to start with multiple agents. | 4/5/5 | 4.7 | 4/5/5 | 4.7 |  |
| 54 | 2.5 | What should a multi-agent design be compared against? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 55 | 2.6 | How should you decide between RAG and fine-tuning? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 56 | 2.6 | Why is fine-tuning a poor way to add facts? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 57 | 2.6 | What should you try first when output quality is poor, and why? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 58 | 2.6 | Name two good reasons to fine-tune. | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 59 | 2.6 | What must exist before you fine-tune? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 60 | 2.7 | Why does batching raise LLM serving throughput almost for free at first? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 61 | 2.7 | What eventually limits batch size? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 62 | 2.7 | What is goodput? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 63 | 2.7 | Total latency of a streamed answer, in terms of TTFT and TPOT? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 64 | 2.7 | When does provisioned capacity lose money compared with pay-as-you-go? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 65 | 2.7 | Why keep headroom instead of running servers near 100% busy? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 66 | 3.1 | What problem does an AI gateway solve? | 5/5/4 | 4.7 | 5/5/4 | 4.7 |  |
| 67 | 3.1 | Why should an AI gateway limit tokens rather than requests? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 68 | 3.1 | What is the risk in an untested fallback chain? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 69 | 3.1 | When is a gateway unnecessary? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 70 | 3.1 | Which risk do a gateway's limits mainly defend against? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 71 | 3.2 | What is the difference between direct and indirect prompt injection? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 72 | 3.2 | Name three ways to implement an input guardrail. | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 73 | 3.2 | Why can't input guardrails be the only defence against prompt injection? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 74 | 3.2 | With attacks at 0.1% of traffic and a 1% false-alarm rate, what share of blocks are real attacks? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 75 | 3.2 | When is it unsafe to run guardrails in parallel with the model call? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 76 | 3.3 | What is context engineering? | 5/5/4 | 4.7 | 5/5/4 | 4.7 |  |
| 77 | 3.3 | What is context rot? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 78 | 3.3 | What does "lost in the middle" mean, and what do you do about it? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 79 | 3.3 | Trimming vs summarising history? | 5/5/4 | 4.7 | 5/5/4 | 4.7 |  |
| 80 | 3.3 | In a tool-heavy agent, what usually takes most of the context? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 81 | 3.3 | How does structured note-taking help? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 82 | 3.4 | What are the two pipelines in a RAG system? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 83 | 3.4 | Why combine keyword (BM25) and vector search? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 84 | 3.4 | How does Reciprocal Rank Fusion score a document? | 4/5/4 | 4.3 | 4/5/4 | 4.3 |  |
| 85 | 3.4 | What is the division of labour between retrieval and reranking? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 86 | 3.4 | What does contextual retrieval do? | 3/5/3 | 3.7 | 5/5/5 | 5.0 | Number recall, 28 words; trimmed to the mechanism and the rough effect |
| 87 | 3.4 | Where must document permissions be enforced in RAG? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 88 | 3.4 | Why push retrieval quality work into indexing rather than query time? | 2/5/5 | 4.0 | 5/5/5 | 5.0 | Third copy of the 200k-token rule; now a 3.4 lesson |
| 89 | 3.5 | What makes retrieval "agentic"? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 90 | 3.5 | Query fan-out vs an agent loop? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 91 | 3.5 | Why does fan-out fail on multi-hop questions? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 92 | 3.5 | What is corrective retrieval? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 93 | 3.5 | Why do some coding agents use grep instead of a vector index? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 94 | 3.5 | What is the main failure mode of agentic retrieval? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 95 | 3.6 | What does an approximate nearest neighbour (ANN) index trade, and for what? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 96 | 3.6 | How do HNSW and IVF differ? | 4/5/3 | 4.0 | 5/5/5 | 5.0 | 33 words; tightened |
| 97 | 3.6 | Why is post-filtering dangerous with selective filters? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 98 | 3.6 | What must happen when you change embedding model? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 99 | 3.6 | What is the first question to ask before choosing a vector database? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 100 | 3.7 | In what order do you choose a model? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 101 | 3.7 | Why pin a model version in production? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 102 | 3.7 | What does a model retirement date mean for your system? | 3/5/5 | 4.3 | 5/5/5 | 5.0 | Duplicate of 3.3 and 0.1; now a 3.7 lesson |
| 103 | 3.7 | What can go wrong when you pick the cheapest model whose eval score meets the target? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 104 | 3.7 | What should a model upgrade go through? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 105 | 3.8 | What does continuous batching change? | 2/5/5 | 4.0 | 5/5/5 | 5.0 | Duplicate of 0.2; now continuous batching |
| 106 | 3.8 | What is the KV cache, and why does it limit concurrency? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 107 | 3.8 | What problem does a paged KV cache solve? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 108 | 3.8 | Why is speculative decoding lossless? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 109 | 3.8 | What does chunked prefill fix? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 110 | 3.9 | Name the five workflow patterns. | 4/5/5 | 4.7 | 4/5/5 | 4.7 |  |
| 111 | 3.9 | How does orchestrator-workers differ from parallelisation? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 112 | 3.9 | What gives an agent "ground truth" about its progress? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 113 | 3.9 | What stopping conditions should every agent have? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 114 | 3.9 | Manager pattern vs handoff? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 115 | 3.9 | What limits the benefit of an evaluator-optimizer loop? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 116 | 3.9 | What separates a workflow from an agent? | 5/5/4 | 4.7 | 5/5/4 | 4.7 |  |
| 117 | 3.9 | Why is "agentic" better treated as a spectrum than a yes/no? | 5/5/4 | 4.7 | 5/5/4 | 4.7 |  |
| 118 | 3.10 | MCP vs A2A in one line each? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 119 | 3.10 | What three things can an MCP server expose? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 120 | 3.10 | What is an A2A agent card? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 121 | 3.10 | How does a shared protocol change integration count? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 122 | 3.10 | What is token passthrough, and why is it forbidden in MCP? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 123 | 3.10 | Which topology contains errors best? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 124 | 3.11 | What is the difference between working memory and long-term memory in an agent? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 125 | 3.11 | Semantic, episodic or procedural: "chose plan B last week", "prefers British English", "always confirm identity before a card freeze"? | 3/5/5 | 4.3 | 5/5/5 | 5.0 | Name recall; now classify three examples |
| 126 | 3.11 | What is memory consolidation? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 127 | 3.11 | What is memory poisoning, and one control for it? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 128 | 3.11 | Why is replaying full transcripts a poor memory strategy? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 129 | 3.11 | Name two privacy controls for agent memory. | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 130 | 3.12 | What do structured outputs guarantee, and what don't they? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 131 | 3.12 | What are three layers of grounding check, cheapest first? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 132 | 3.12 | What can a deterministic quote check not catch? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 133 | 3.12 | Why treat model output as untrusted before it reaches a browser, database or shell? | 3/4/4 | 3.7 | 5/5/5 | 5.0 | Asked for an OWASP number; now the reason |
| 134 | 3.12 | Why is streaming a problem for output guardrails? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 135 | 3.13 | What is the difference between prompt caching and response caching? | 5/5/4 | 4.7 | 5/5/4 | 4.7 |  |
| 136 | 3.13 | How should you order a prompt to get prompt-cache hits? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 137 | 3.13 | When does prompt caching cost more than it saves? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 138 | 3.13 | Why is semantic caching risky for a bank assistant? | 5/5/4 | 4.7 | 5/5/4 | 4.7 |  |
| 139 | 3.13 | Besides cost, what does prompt caching improve? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 140 | 3.14 | Why add jitter to exponential backoff? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 141 | 3.14 | Which errors should a client retry? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 142 | 3.14 | Why must retried actions be idempotent? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 143 | 3.14 | What does durable execution give a long agent run? | 5/5/4 | 4.7 | 5/5/4 | 4.7 |  |
| 144 | 3.14 | What is background mode, and when do you need it? | 2/5/5 | 4.0 | 5/5/5 | 5.0 | Third batch-API card; now background mode |
| 145 | 3.15 | What are the three kinds of grader, and when do you use each? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 146 | 3.15 | Name three biases of LLM judges. | 4/5/5 | 4.7 | 4/5/5 | 4.7 |  |
| 147 | 3.15 | Why measure retrieval and generation separately in a RAG system? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 148 | 3.15 | What is the difference between pass@k and pass^k? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 149 | 3.15 | Capability evals vs regression evals? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 150 | 3.15 | Why are 100 eval cases too few to catch a 5-point regression? | 3/5/5 | 4.3 | 5/5/5 | 5.0 | Duplicate of 5.1; now why the number matters |
| 151 | 3.16 | What is a span in an agent trace? | 5/5/4 | 4.7 | 5/5/4 | 4.7 |  |
| 152 | 3.16 | Head sampling vs tail sampling? | 5/5/4 | 4.7 | 5/5/4 | 4.7 |  |
| 153 | 3.16 | Why aren't errors and latency enough to monitor an AI system? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 154 | 3.16 | Why instrument agents with OpenTelemetry's GenAI conventions? | 3/5/4 | 4.0 | 5/5/5 | 5.0 | Definition recall; now why use it |
| 155 | 3.16 | Name two controls for sensitive content in traces. | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 156 | 3.16 | Which metrics matter most per model call? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 157 | 3.17 | If you build on a hosted model, which security controls are yours? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 158 | 3.17 | Where should an agent's tool calls be authorised? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 159 | 3.17 | Why is a RAG index a security boundary? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 160 | 3.17 | What is an MCP rug pull? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 161 | 3.17 | What can tool pinning not catch? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 162 | 3.17 | Why must red teaming be adaptive? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 163 | 3.18 | What do SFT, preference tuning and reinforcement fine-tuning each learn from? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 164 | 3.18 | What is distillation? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 165 | 3.18 | How does LoRA make fine-tuning cheap? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 166 | 3.18 | Why does a fine-tune carry ongoing cost? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 167 | 3.18 | When does reinforcement fine-tuning not help? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 168 | 3.19 | What is an agent harness? | 5/5/4 | 4.7 | 5/5/4 | 4.7 |  |
| 169 | 3.19 | Why can't you compare two agents' benchmark scores as if they measured the models? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 170 | 3.19 | Inner harness vs outer harness? | 5/5/4 | 4.7 | 5/5/4 | 4.7 |  |
| 171 | 3.19 | Guides vs sensors? | 5/5/4 | 4.7 | 5/5/4 | 4.7 |  |
| 172 | 3.19 | Why re-examine a harness after a model upgrade? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 173 | 3.19 | What is harness engineering? | 5/5/4 | 4.7 | 5/5/4 | 4.7 |  |
| 174 | 3.20 | Why does plain top-k retrieval fail on "the city of the company led by Alice"? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 175 | 3.20 | What limits how much a knowledge graph helps? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 176 | 3.20 | On which questions did plain retrieval match or beat GraphRAG in independent tests? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 177 | 3.20 | Name four checks before running model-written SQL. | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 178 | 3.20 | Why is execution accuracy alone a poor text-to-SQL metric? | 5/5/4 | 4.7 | 5/5/4 | 4.7 |  |
| 179 | 4.1 | Why is a RAG-style inference workload often prefill-bound? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 180 | 4.1 | Why use prefix-aware routing instead of round-robin? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 181 | 4.1 | What should an inference platform autoscale on? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 182 | 4.1 | Why separate interactive and bulk pools? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 183 | 4.1 | What counts as a model change on a self-hosted platform? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 184 | 4.2 | Why is the enterprise RAG assistant a workflow, not an agent? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 185 | 4.2 | In this design, which Rule-of-Two properties are present? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 186 | 4.2 | Why filter by permission inside the search rather than after it? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 187 | 4.2 | What was the biggest cost lever in this system, and why? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 188 | 4.2 | What should the assistant do when the grounding check fails? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 189 | 4.2 | What usually limits answer quality in enterprise RAG first? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 190 | 4.3 | Why should a gateway's availability target exceed any single provider's? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 191 | 4.3 | Why size an AI gateway for concurrent connections rather than request rate? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 192 | 4.3 | What must fallback rules respect besides model quality? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 193 | 4.3 | Why log usage records rather than prompt text by default? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 194 | 4.3 | Which caching should an enterprise gateway allow, and which not? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 195 | 4.4 | Why is a contract-review assistant built as a workflow rather than an agent? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 196 | 4.4 | How do you make sure the assistant never cites text that isn't in the contract? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 197 | 4.4 | Which error matters most in contract review, and how does that shape the quality bar? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 198 | 4.4 | Why may the second-pass check only raise severity? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 199 | 4.4 | Why send the whole contract rather than retrieved chunks? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 200 | 4.4 | Why doesn't retrieval alone make a legal assistant reliable? | 5/5/4 | 4.7 | 5/5/4 | 4.7 |  |
| 201 | 4.5 | What did Moffatt v. Air Canada establish for customer-facing AI? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 202 | 4.5 | How does the support-agent design raise pass^k? | 2/5/4 | 3.7 | 5/5/5 | 5.0 | Duplicate of 2.2; now how this design raises it |
| 203 | 4.5 | Why put eligibility checks in a policy engine rather than the prompt? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 204 | 4.5 | Why measure resolution and repeat contacts rather than containment? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 205 | 4.5 | What should a hand-over to a human include? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 206 | 4.5 | Which leg of the lethal trifecta is limited by binding tools to the customer's session? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 207 | 4.6 | What is usually the bottleneck of a background coding agent platform? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 208 | 4.6 | Why run coding agents in two phases (setup, then agent)? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 209 | 4.6 | Why do coding agents need both filesystem and network isolation? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 210 | 4.6 | What preserves separation of duties when an agent writes code? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 211 | 4.6 | Which legs of the lethal trifecta does a coding agent have, and which does this design break? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 212 | 4.6 | Why cap background coding tasks to review capacity? | 2/5/4 | 3.7 | 5/5/5 | 5.0 | Duplicate of 5.5; now the page's own finding |
| 213 | 4.7 | What must a release gate compare, besides absolute thresholds? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 214 | 4.7 | Why must a judge be calibrated before it can gate a release? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 215 | 4.7 | Why keep a held-out slice of the eval set? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 216 | 4.7 | What is usually the scarcest resource in an eval pipeline? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 217 | 4.7 | Why must changes to thresholds and eval sets themselves be reviewed? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 218 | 4.8 | What is the first question to ask about any AI system design? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 219 | 4.8 | Name three questions to ask about any AI design before choosing components. | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 220 | 4.9 | What is a dark factory in software? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 221 | 4.9 | Why keep a factory's acceptance scenarios hidden from the building agent? | 5/5/4 | 4.7 | 5/5/4 | 4.7 |  |
| 222 | 4.9 | What is the "shared blind spot" risk in a software factory? | 5/5/4 | 4.7 | 5/5/4 | 4.7 |  |
| 223 | 4.9 | In a software factory, what usually dominates token cost: writing code or validating it? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 224 | 4.9 | What does sampled human review of dark-lane changes buy? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 225 | 4.9 | What independent evidence is there that dark factories are safe for high-stakes systems? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 226 | 4.10 | Why measure "confident wrong answers" separately from accuracy in text-to-SQL? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 227 | 4.10 | Why doesn't voting over several candidate queries fix a misunderstood business term? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 228 | 4.10 | Why compare query results rather than SQL text in evals? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 229 | 4.10 | Why must model-written SQL run as the user, not a service account? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 230 | 4.10 | What does running five candidate queries cost besides model tokens? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 231 | 5.1 | Roughly how many tokens is a page of English text? | 2/5/5 | 4.0 | 5/5/5 | 5.0 | Duplicate of 0.1; now a different number |
| 232 | 5.1 | What does a prompt-cache read cost relative to normal input? | 2/5/5 | 4.0 | 5/5/5 | 5.0 | Duplicate of 2.1; now cache pricing |
| 233 | 5.1 | How much KV cache does one 128k-token request need on an 8B model? | 2/5/5 | 4.0 | 5/5/5 | 5.0 | Third batch-API card; now KV-cache memory |
| 234 | 5.1 | How many bytes per parameter for 16-bit, 8-bit and 4-bit weights? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 235 | 5.1 | How precise is a pass rate measured on 100 cases? | 4/4/5 | 4.3 | 5/5/5 | 5.0 | Extended with the 90% case from the 3.7 fix |
| 236 | 5.1 | How many more tokens do agents and multi-agent systems use than a chat? | 2/5/5 | 4.0 | 5/5/5 | 5.0 | Third 200k card; now the token multipliers |
| 237 | 5.1 | About how much more accelerator time does a decode token take than a prompt token? | 2/5/4 | 3.7 | 5/5/5 | 5.0 | Duplicate of 0.2; now the number behind it |
| 238 | 5.1 | About how many tokens does one tool definition cost, on every call? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 239 | 5.1 | A task passes 90% of the time per run. How often does it pass four runs in a row? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 240 | 5.2 | Why does the primer keep product names out of its main pages? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 241 | 5.2 | What usually decides the choice of AI platform in an enterprise, before model quality? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 242 | 5.2 | What does "(not verified)" mean in the cloud mapping? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 243 | 5.3 | A provider's docs describe "sequential orchestration". Which primer pattern is it? | 3/4/5 | 4.0 | 5/5/5 | 5.0 | Question named three providers, answer four; now applied |
| 244 | 5.3 | Why keep a pattern crosswalk at all? | 3/5/5 | 4.3 | 5/5/5 | 5.0 | Provider-name trivia; now why the page exists |
| 245 | 5.3 | A guide recommends "reflection". Which primer pattern is that? | 2/5/5 | 4.0 | 5/5/5 | 5.0 | Pure author trivia; now applied to a term you'll meet |
| 246 | 5.4 | Why does an agent need the OWASP Agentic Top 10 as well as the LLM Top 10? | 3/5/3 | 3.7 | 5/5/5 | 5.0 | 25-word list recall; now the reason |
| 247 | 5.4 | What is agent goal hijack (OWASP ASI01)? | 3/5/5 | 4.3 | 5/5/5 | 5.0 | ID recall; now what it is |
| 248 | 5.4 | What is the FINOS AI Governance Framework? | 3/5/3 | 3.7 | 5/5/5 | 5.0 | 31 words; trimmed |
| 249 | 5.4 | When do EU AI Act high-risk obligations for Annex III systems apply after the Digital Omnibus? | 4/5/4 | 4.3 | 4/5/4 | 4.3 | Kept: dates are what the page is for; re-check at each review |
| 250 | 5.4 | What should you bring to a review board for an AI system? | 2/5/5 | 4.0 | 5/5/5 | 5.0 | Article-number trivia; now what to bring to a review board |
| 251 | 5.5 | Why read vendor engineering posts with care? | 2/5/5 | 4.0 | 5/5/5 | 5.0 | Third copy of one finding; now how to read the page |
| 252 | 5.5 | What lesson does Klarna's customer-service reversal teach about measuring AI support? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 253 | 5.5 | What did METR's 2025 trial show about perceived vs measured productivity? | 4/5/5 | 4.7 | 4/5/5 | 4.7 |  |
| 254 | 5.6 | What does TTFT measure? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 255 | 5.6 | What is a semantic layer? | 2/5/5 | 4.0 | 5/5/5 | 5.0 | Fourth workflow-vs-agent card; now a glossary term no card covered |
| 256 | 5.7 | Your RAG assistant misses questions that contain exact product codes. Which pattern fixes that, and why? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 257 | 5.7 | The right passage is retrieved but ranked twelfth, below the cut-off. Which pattern? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 258 | 5.7 | When should you add a retrieval or agent pattern? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 259 | 5.7 | Tool definitions take 55,000 tokens on every call. Which pattern helps, and when? | 2/5/5 | 4.0 | 5/5/5 | 5.0 | Fourth workflow-vs-agent card; now a problem-to-pattern card like the rest of 5.7 |
| 260 | 5.7 | Plain retrieval answers lookups but fails "the city of the company led by X". Which pattern, and what limits it? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
| 261 | 5.7 | Which pattern stops injected text in a document from changing which tools an agent calls? | 5/5/5 | 5.0 | 5/5/5 | 5.0 |  |
