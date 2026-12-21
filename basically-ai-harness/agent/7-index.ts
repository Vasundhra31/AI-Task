
import { runHarness } from "./6-harness.js";

// Use a lightweight model for the browser agent demo.
const MODEL = "anthropic/claude-haiku-4.5";

const TASK = `
Read the top story on Hacker News and report its title and score.

Go to https://news.ycombinator.com.
Call browser_get_stories to retrieve the ranked stories.
Use the first story in the returned list.
Do not click, vote, upvote, or interact with the page.
Call browser_get_text to read the visible page content
and find the score for that same story.
Report its exact title and score.
`.trim();

console.log(`Model: ${MODEL}`);
console.log("Task: Read top Hacker News story\n");

const result = await runHarness({
  model: MODEL,
  task: TASK,
});

console.log(`\nAnswer: ${result.answer}`);
console.log(`Stopped by: ${result.stoppedBy}`);
console.log(`Iterations: ${result.iterations}`);
