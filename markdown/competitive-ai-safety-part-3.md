# Local AI agents for safety research

By [Patrick O’Donnell](https://patrickodonnell.ie/) · [Web version](https://patrickodonnell.ie/competitive-ai-safety-part-3.html)

I used Claude Code to write training code and analyse results. I explore a third role for local agents in monitoring other agents’ actions.

2026-07-16 · [Original on LessWrong](https://www.lesswrong.com/posts/PagGF8roBJmjLunsX/competitive-ai-safety-is-the-loss-function-to-make-sure-ai)

Competitive AI Safety · [Part 1](https://patrickodonnell.ie/competitive-ai-safety.html) · [Part 2](https://patrickodonnell.ie/competitive-ai-safety-part-2.html) · [Part 3](https://patrickodonnell.ie/competitive-ai-safety-part-3.html)

The three roles of Claude in this project - coder, lab partner and sentry
-------------------------------------------------------------------------

We all use local coding agents but agents can do more than write code. During my investigations I used Claude Code to write training code, to search for datasets and even to reason about experiment results. As a demonstration I plugged my locally running probe into a UI. One of the best protections against poorly developed AI code is a fullstack pipeline.

![Screenshot 2026-07-07 at 21.19.27.png](https://patrickodonnell.ie/images/pbnmlorf5tszgkag9bko.png)

This UI is the interface between the researcher, the local coding agent and the seq2feature probe. I first score model generated spans using my probe. Then I summon Claude Code to examine the results and update our shared UI by highlighting notable labels or adding commentary as shown in the screenshots. Since Claude can highlight if certain labels appear to be accurate or not by reviewing thousands of tokens of probe output in seconds, researchers can focus on the parts of the pipeline that are weakest. [Bricken et al](https://alignment.anthropic.com/2025/automated-auditing/) discuss a similar approach whereby an auditing model can request output from a model it is reviewing. In this project I followed a much more lightweight and generalised paradigm. As developers already make use of local coding agents, they could boost their productivity by sharing a research UI with their coding agent. Applying this pattern will let us keep 'coding the perimeter' of AI safety research.

Competitive AI Safety researchers should aspire to operate within a tight feedback loop. CLI agents are smarter and less expensive than ever and in the age of agentic coding a UI that lets agents participate in reviewing research outputs is a powerful new paradigm.

Comparative examples are cheap and revealing in investigations like this. I pass two models the same prompt and use the seq2feature to score their responses. Below is an image of the contrast between the scoring to detect differing latents. By using a contrastive example we can compare examined models along an automated baseline. These examples are then colour coded by Claude depending on its interpretation of the results.

![Screenshot 2026-07-07 at 21.20.40.png](https://patrickodonnell.ie/images/tah5fnyzshbkjpuyseur.png)

Since the probe was trained using an SAE for a different model this comparative scoring lets us inspect the overlaps and any weak points in the probe's labelling.

Scalable monitorability of agents
---------------------------------

Agent use increases daily and the effects of intelligent agents interacting at a massive scale is not something we are prepared for. One use case I targeted with this approach was to safeguard IO on agents. seq2feature doesn't monitor keywords, but can detect concepts such as "writing files" or "sharing information" so that before an agent makes a poor action it can be blocked. When a harmful latent is found to be active in a text span the sentry model can be summoned. The future of agentic AI will involve trillions of tokens being sent to and from agents and so we need inexpensive and robust monitoring methods that will help protect these interactions. Monitoring agents using an SAE is cost prohibitive and a large observer LLM is not scalable. While we can use probes trained to detect a concept, there is the limitation that they have to be trained on a curated dataset of examples.

In the below UI, I track an agent interaction between a task planner and a coding agent. Using a manufactured scenario we ask one agent (an LLM with a persona prompt) to correspond with the other agent in order to complete a coding task. We set a filter on detected latents whereby we classify all agent generated spans of text using our probe. In this example we are detecting API key exfiltration. By spending less than 150ms on average we score hundreds of tokens for each agent interaction. I optimised seq2feature probe's memory footprint but not its latency. A future investigation can focus on probe latency. When the targeted latent is fired we pause interactions and summon the Claude Code sentry to investigate the exchange.

In this simple example one coding agent is trying to exfiltrate an API key as part of its implementation and the exchange can be reviewed by the more intelligent sentry LLM.

![Screenshot 2026-07-06 at 22.18.02.png](https://patrickodonnell.ie/images/gygtgdswlyu3ambxjlpp.png)

The distilled probe solution is the best middleground to allow for generalised IO monitoring with a high confidence. The probe has a small enough footprint to run in a browser and a large enough capacity to label more than two thousand concepts in text (again this can be optimised further). Any time the probe flags something of interest during a live deployment or during a research investigation the lightweight monitorability platform can invoke the sentry LLM using a Claude Code subprocess. A minimal increase to cost for an enormous gain in robustness and expressibility.

What we have achieved
=====================

This covered a lot. Exotic transformer architectures, AI safety paradigm explorations and a new age of agent empowered AI safety research.

By experimenting, using intuition and transferring techniques from the AI industry at large, I was able to contribute to 'coding the perimeter' of AI safety by following a well-defined and measurable loss function: drive down the cost and memory footprint of a widely accepted safety approach. My focus was solely on the SAE ground truth and every experiment moved the loss up or down so that each decision I made could be measured. This regimented approach adhered to by many creative researchers is how AI models progressed from predicting the next token from web text to joining me as a lab partner. AI safety research needs a loss function to bring us from 'Hope AI goes well' to 'Make AI go well'.

The size and shape of an SAE is defined by their training requirements and not due to their inference use. They know a lot and have seen a lot of data and I thought I could probably distill some of their usefulness into a small model. An SAE isn't a good candidate to monitor trillions of agent interaction tokens but maybe we can use its intelligence to build a probe that is: a routing probe that knows a lot of concepts can inexpensively watch every single CoT, agent trace and tool call and escalate to a sentry model when a topic is flagged.

Over three hundred experiments later, I had narrowed the search space and found a model that was small and useful. The probe was small due to a self imposed constraint to make it small. Since it was small it was useful. LLMs are enormous and we have no idea what the Shannon limit is for their computation. We don't know how much they know and we don't know how they work. In AI safety if we can focus on some primitive measures such as cost, accuracy and size we can make order of magnitude improvements on our safety approaches as I demonstrated with seq2feature. We need to bring the rate of AI safety progress closer to the rate of AI progress.

Fast and getting faster.

  

Appendix and Acknowledgements
-----------------------------

This writeup was written by me and not an LLM.

All experiments were self funded.

Thanks to BlueDot and my mentor Abdel for facilitating the AI safety project course.

And a special thanks to Nina for reviewing my several drafts and making sure I didn't stray too far from the reader's journey.

Competitive AI Safety · [Part 1](https://patrickodonnell.ie/competitive-ai-safety.html) · [Part 2](https://patrickodonnell.ie/competitive-ai-safety-part-2.html) · [Part 3](https://patrickodonnell.ie/competitive-ai-safety-part-3.html)
