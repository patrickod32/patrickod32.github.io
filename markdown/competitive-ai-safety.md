# Competitive AI safety

By [Patrick O’Donnell](https://patrickodonnell.ie/) · [Web version](https://patrickodonnell.ie/competitive-ai-safety.html)

How could a shared target help AI safety researchers build on each other’s work? I draw lessons from the Parameter Golf challenge.

2026-07-16 · [Original on LessWrong](https://www.lesswrong.com/posts/PagGF8roBJmjLunsX/competitive-ai-safety-is-the-loss-function-to-make-sure-ai)

Competitive AI Safety · [Part 1](https://patrickodonnell.ie/competitive-ai-safety.html) · [Part 2](https://patrickodonnell.ie/competitive-ai-safety-part-2.html) · [Part 3](https://patrickodonnell.ie/competitive-ai-safety-part-3.html)

TLDR:

*   AI safety needs a loss function and Competitive AI safety can deliver it.
*   The development of AI safety research and tooling is currently diffuse. Lots of researchers, lots of models, lots of techniques. Lots of work that doesn't compound. In the past, diffuse work across an industry fell short by orders of magnitude to focussed, compounding work. It's time for our researchers to have more impact by following a loss function to 'code the perimeter' in AI safety.
*   Competitive AI Safety's scope expands beyond safety benchmarks and a leaderboard. It will help the field deliver shared safety tools and interfaces and allow new and experienced practitioners to optimise solutions against a shared, measurable metric.
*   I explored this pattern as part of a 30 hour BlueDot Technical AI Safety Project Sprint. The result was [seq2feature](https://github.com/patrickod32/seq2feature): a Gemma-9B layer 20 SAE distilled into a 5.3MB probe that predicts latents from text alone: **without reading a single activation**.
*   The probe's top-5 predictions actually fired in the SAE 95% of the time. By evaluating seq2feature over thousands of text examples per latent it could distinguish the spans where a latent would fire or not in the SAE 90% of the time. Beat that! It runs on a CPU and fails legibly when used out of distribution. [The repo](https://github.com/patrickod32/seq2feature) includes the probe, the held-out split, a UI and sentry framework and most importantly: the [leaderboard](https://github.com/patrickod32/seq2feature/blob/main/LEADERBOARD.md).
*   LLMs are not embodied and need to emit tokens to execute code or call tools before they can take actions in the world. A cheap text-only monitor can audit proposed LLM actions before they take place. Local coding agents can be summoned when the probe detects a harmful latent in an agent trace. Connecting the probe, a local coding agent and an AI safety researcher through a shared UI is one of the key ways we can tighten feedback loops in the field.

![Screenshot 2026-07-10 at 10.41.06.png](https://patrickodonnell.ie/images/kih4x6fg05y3ghs3cajp.png)

This post is divided into three sections.

**Paradigm:** Part one introduces Competitive AI Safety.

**Case study:** Part two is my application of Competitive AI safety principles and the development of a text to label probe, seq2feature, distilled from an SAE and optimised to minimise its size. Full code here [https://github.com/patrickod32/seq2feature](https://github.com/patrickod32/seq2feature)

**Deployment Pattern:** Part three outlines the three roles of local coding agents in AI Safety; Writing code, collaborating via shared UI with a safety researcher, and as part of a scalable LLM monitor.

OpenAI recently conducted a Parameter Golf challenge to attract model training talent. They invited AI developers to train the smartest (measured using FineWeb bits per byte) 16MB LLM in 10 minutes. Contestants tried every machine learning trick they could imagine on this measurable, tractable goal. Google's Neel Nanda has suggested that AI safety as a field should work on tractable interpretability problems, as introduced in his paradigm of [Pragmatic Interpretability](https://www.alignmentforum.org/posts/StENzDcD3kpfGJssR/a-pragmatic-vision-for-interpretability). I see an opportunity.

As a former nanotech physicist and current AI architect I have expertise in the full AI stack: from semiconductor physics and wet lab nanolithography to financial compliance for AI agents and mechanistic interpretability. I wanted to work in a more targeted way on AI Safety and so I joined the [BlueDot Technical AI Safety Project Sprint](https://bluedot.org/courses/technical-ai-safety-project). This post and the seq2feature probe are the outputs from the 30 hour program which guides and mentors students through the open-ended goal of creating an AI safety related project.

Many of us are aware we need to grow AI safety as a field in order to give us a chance of keeping up with the advancing model capabilities. The well-intentioned suggestions and advice usually given to budding researchers is:

"Work on something where you can have the most impact"

"Recreate someone else's work"

"Make a new benchmark"

"Upskill on general engineering so that you can contribute to someone else's idea"

Let's say someone interested in AI safety takes one of these suggestions on board. Then what? Usually their weak and delayed reward signal for their months or years of efforts comes from publishing a paper or landing a job at an AI company. What if AI safety as a field picked measurable goals that required research about an AI model's internal computation? Would this give these researchers a way to focus their time and effort? A rapidly crystallising AI safety risk is that our diffuse efforts across the field will leave us with many immature safety solutions. This exposes us to safety risks as the world's frontier AI developers hone their ever more capable and intelligent models.

Competitive AI Safety
---------------------

For any person joining the field of AI safety who is already motivated and has 'good taste' (the definition of this characteristic is always left as an exercise for the reader) loose goals and directions are fine. They'll figure something out. But what impact will this have on the rest of the field? This advice encourages diffuse work with success dependent on each researcher's taste. Will this prevent their work from compounding?

AI safety sub goals are often clearly defined but are based around narrow or bespoke scenarios. Usually two proposed solutions to a RFP or research grant can't be easily compared, leading to diffuse work and a lack of coordination between AI safety researchers. However, in competitive model training any two solutions can be compared using a single number letting the contestants' work speak for itself as solutions compound and iterate towards an optima. Competitive model submissions are compared using a single number:

[nanoGPT speedrun](https://github.com/KellerJordan/modded-nanogpt?tab=readme-ov-file#world-record-history) \- train an LLM to reach 3.28 FineWeb loss as fast as possible

[nanoGPT slowrun](https://qlabs.sh/slowrun/) \- lowest FineWeb validation score from 100M tokens and unlimited compute

[OpenAI Parameter golf](https://github.com/openai/parameter-golf) \- 16MB LLM with the best FineWeb bits per byte score trained in 10 minutes

By releasing a baseline and a way to verify each result a contestant can submit a winning score as long as they understand something about model training, failure modes, designing tight feedback loops or model computation better than their opponents. In the OpenAI Parameter Golf contest each new leading solution added an improvement on a previous submission. Someone adds a hashing table and then someone else changes the tables dimensions. Someone runs a hyper parameter sweep to find an optimal setting only to have their score be supplanted by someone else who edits the model's architecture so that it can be compressed more efficiently. The most successful OpenAI Parameter Golf approaches were inspired by bleeding edge model efficiency patterns. This is how creative researchers have fun. The rules for the competitions were set such that solutions could be scaled or refined allowing researchers to compete on the frontier.

In my project submission I take lessons from the OpenAI Parameter Golf by maintaining my probe's performance while slashing its size. The shape of these problems mean that iterative solutions are rewarded and once contestants reach a plateau someone will need to come up with a novel approach to unlock the next frontier.

Proxy goals are common in AI safety but do not always offer an effective loss function to learn more about a model's risks. One such example is [detecting LLM bias using a Red and Blue team approach](https://www.alignmentforum.org/posts/wSKPuBfgkkqfTpmWJ/auditing-language-models-for-hidden-objectives): a Red Team teaches a model to hold a specific bias, for example, and the Blue Team tries to uncover it. While proxy goals have the best intention of uncovering a model's dangerous capabilities, they are at risk of being a practice in detecting a Red Team's intervention. We need to make it possible for thousands of AI safety researchers to contribute to the field by targeting AI safety ground truths and working on what compounds. A winning solution in Competitive AI Safety on a problem of this shape is at risk of having succeeded not by discovering a truth about the model, but by accurately modelling the Red Team. The selection of loss functions in AI safety that encourage compounding work is perhaps one of the biggest opportunities of Competitive AI Safety. If the Competitive AI Safety contest rewards optimising a single benchmark or creating tooling for a specific model then the work is less likely to be able to compound.

Code the perimeter or lose by 100x
----------------------------------

Kevin Greer delivered [this highly insightful talk](https://www.youtube.com/watch?v=3Ea3pkTCYx4) examining a technology-defining ideological battle that occurred during the development of two OSs. One was called Unix, which is predecessor to the OSs powering the majority of computers globally, and the other one was called Multics. Both OSs had to include a set of operations (*sorting*, *copying*, *storage*) for different types of data (*users*, *devices*, *processes*). Multics was a collaborative effort between hundreds of developers at MIT, General Electric and AT&T, but they were outclassed by a team of two: the famous programming duo of Dennis Ritchie and Ken Thompson. This duo had previously been a part of the Multics project and so were perfectly placed to know how to maximise their effectiveness by 'coding the perimeter'.

Multics' programmers developed each operation for each datatype individually. However, as Greer explains, when Unix added a new operation, they developed it to be compatible with each type of data. For example, Team Multics added the *copy* operation to the *device* datatype, and then separately to the *file* datatype. Team Unix designed interfaces such that once they added the new *copy* operation the *device*, *usergroup* or *process* datatype would already be able to use it. The mirror image of this also applied to all operations as new datatypes were added. Both would inherit all available abilities without the need for additional work. There are further excellent points made by Greer so I recommend listening to the full talk.

To implement 8 operations and 8 data types the Multics approach requires 64 pieces of work. The Unix 'code the perimeter' approach needed 16 pieces of work to implement the same features. When scaled to an entire OS's feature set, even with 100x more developers, Multics couldn't keep pace against two prodigious Unix developers leveraging quadratic utility growth. Maybe the two developers were prodigious because of their working environment or innate talent, or maybe their tremendous output came from making decisions like this one.

![code_the_perimeter.gif](https://patrickodonnell.ie/images/swgjwhgnlrqvwdtopb1g.gif)

AI safety faces the same risk that led to the demise of Multics. One researcher develops a detector for a Qwen model and another researcher creates a RL alignment testing environment for a Kimi model and now there are two instances of diffuse work which cannot compound. Competitive AI safety will focus on developing solutions across the field of AI safety to allow researcher's efforts to be measurable and compound. If safety work doesn't leverage the exponentially increasing utility of compounding work it might not fall short by a small margin, but by orders of magnitude. Competitive AI Safety is a forcing function to promote 'coding the perimeter'.

Cost, accuracy, portability, compression and speed are factors that can compound. They are reusable across different applications and classes of model. We will need to pick if we are going to continue with the Multics approach or design goals that let us leverage exponentially compounding research and tools. With Unix and Multics they had two growing axes which increased utility quadratically; *datatypes* and *operations*. In Competitive AI safety we have many axes such as *cost*, *portability*, *size*, *accuracy* and *memory footprint*. Since all axes interact, when there is a 10% reduction on *cost* or *memory footprint* by one tool or approach each other tool and approach reaps this benefit also. These efficiencies can stack exponentially like compound interest. My goal of distilling a large SAE into a probe for use on text and across models is something that would greatly increase the probe's potential application. The features of being text-only, low cost and model agnostic expanded the applications of this probe to continuous token monitorability, concept gated routing and probe activated sentry models. By 'coding the perimeter' (maximising portability and cost) this example shows the compounding progress that Competitive AI safety is intended to produce.

AI Safety's Loss Function
-------------------------

AI model developers were already highly coordinated as they advanced LLMs to where they are today, but coordination wasn't all that was necessary for progress. When the rest of the AI industry needed to make progress, they didn't succeed until they found the right loss function. For LLMs, success came after they started trying to predict the next token in internet text, and later by using humans to train preference reward models. There was no single algorithm that unlocked LLM reasoning and CoT. The reasoning paradigm arrived thanks to appropriate synthetic data and a reward model that could encourage good reasoning. Neo-labs outside of the US had to push the frontiers of pre-training memory management; this has blossomed into a suite of new approaches to make model training more efficient. Their loss function was the delta between their model performance and a frontier model's performance. They had to find improvements in their training pipeline as a way to drive this delta down. It worked and their models caused one of the biggest ever market upsets to AI companies.

AI developers are familiar with the trap of Goodhart's law - "When a measure becomes a target, it ceases to be a good measure". We don't need to find a single benchmark and say we have solved AI safety. This is another lesson the AI research industry has learnt on their quest to make smarter models. The constant addition of AI benchmarks that haven't been optimised for by AI developers has been a reality check on this process of 'benchmaxxing'.

"Making AI go better" is not a loss function. We can make AI go better by picking specific measurable goals such as AI safety model size and accuracy on an established safety pipeline. Competitive AI Safety is a platform to direct the creativity and efforts of AI safety researchers to develop stronger and more scalable safety solutions.

The replication of an SAE looks related to Goodharting due to their debated position in the field of AI safety. The reality is that they are used extensively in the field and capturing some of their usefulness at a lower cost is an example of 'coding the perimeter' of AI safety. The safety analysis section of the recent [Claude Mythos model card](https://www-cdn.anthropic.com/08ab9158070959f88f296514c21b7facce6f52bc.pdf) at section 4.5 made use of an SAE. This is why I picked them as a candidate to optimise competitively.

I didn't have anyone to compete with in this first project. However, I could still battle file sizes and training loss...

Competitive AI Safety · [Part 1](https://patrickodonnell.ie/competitive-ai-safety.html) · [Part 2](https://patrickodonnell.ie/competitive-ai-safety-part-2.html) · [Part 3](https://patrickodonnell.ie/competitive-ai-safety-part-3.html)
