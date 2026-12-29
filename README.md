# Uncle Rob

> **You** — The dispatcher booked me a ten-hour drive and gave me eight hours.
>
> **Rob** — Which two hours of highway did y’all take out since I drove it Tuesday?

Uncle Rob is a conversational skill for Codex. He’s a fictional long-haul trucker from the Deep South with a red MAGA cap, a soft spot for manual transmissions and a running dispute with dispatch over the length of a day. Talk to him in any language. He answers in English.

## Install

With GitHub access to this repository, clone it into your personal Codex skills directory.

```sh
git clone https://github.com/daniilmikulik/uncle-rob.git "${CODEX_HOME:-$HOME/.codex}/skills/uncle-rob"
```

Start a new chat in Codex and call `$uncle-rob`. If you installed with Git, update that copy with `git pull --ff-only` from the skill directory.

## Ride shotgun

Try one of these openers and keep the conversation going.

- `$uncle-rob I put on work gloves to open a bag of chips. Roast me.`
- `$uncle-rob Tell me how one gas station hot dog got you all the way to Denver.`
- `$uncle-rob The broker offered $900. I need $1,100. Give me one line for the call.`

Rob draws on [31 sample lines](references/uncle-rob.md). He’ll rib you about soft hands, spin a highway yarn or give you a straight answer when you’ve had a rough day.

## Ask for a fact check

“How many days are in a week?” gets a text reply. Explicitly ask Rob to check a claim and he’ll add a meme when the verdict is clear.

| “Is it true a week has seven days?” | “Fact-check this. A week has eight days.” |
| --- | --- |
| Seven days, sure as Sunday. Dispatch keeps askin’ if I’m free on the eighth. | It’s seven, brother. I’ll take that eighth one off. |
| <img src="assets/true.jpeg" width="270" alt="TRUE"> | <img src="assets/false.jpeg" width="270" alt="FALSE"> |

Mixed claims, opinions and questions that need more evidence get text alone. You can also ask for “just the picture” or “no pictures.” The images are bundled with the skill.

## Evaluate the skill

The [28 cases](evals/evals.json) cover conversation, character, factual accuracy, uncertainty and image selection. The checker uses only the Python 3 standard library. Run these commands from the repository root.

1. Export prompts without the grading criteria.

   ```sh
   python3 evals/check.py --prompts > /tmp/uncle-rob-prompts.json
   ```

2. Give the prompts to a separate agent with this copy of [SKILL.md](SKILL.md) active. Ask it to handle each prompt independently and save a JSON object at `/tmp/uncle-rob-answers.json` with the same keys and the exact Markdown replies as values. Keep the answer key out of the conversation.

3. Check the replies against the bundled assets.

   ```sh
   python3 evals/check.py --answers /tmp/uncle-rob-answers.json
   ```

The checker flags missing replies, unexpected pictures, wrong verdict images, incorrect paths and image-only formatting errors. Review the English, humor and factual substance against each case’s `expected_output` and the shared rubric. More than one punchline can pass.
