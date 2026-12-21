
import type { ChatCompletionMessageParam } from "openai/resources/chat/completions";
import { client } from "./2-model.js";
import type { ToolRegistry } from "./1-tools.js";
import { checkGuardrails } from "./4-guardrails.js";

// A single tool call and its result, captured for the trace.
export type ToolEvent = {
  tool: string;
  args: Record<string, unknown>;
  result: string;
};

// One loop iteration: the model either calls tools or gives a final answer.
export type LoopIteration = {
  index: number;
  outcome: "tool_calls" | "answer";
  toolEvents: ToolEvent[];
  contextSize: number;
};

export type LoopResult = {
  answer: string;
  iterations: number;
  trace: LoopIteration[];
  stoppedBy: "model" | "guardrail" | "success";
};

export async function runLoop(
  model: string,
  messages: ChatCompletionMessageParam[],
  tools: ToolRegistry,
): Promise<LoopResult> {
  const trace: LoopIteration[] = [];

  while (true) {
    const iterationIndex = trace.length + 1;

    // Check safety limits before calling the model.
    const guardrail = checkGuardrails(iterationIndex, messages.length);

    if (!guardrail.allowed) {
      console.log(`\nGuardrail stopped the agent: ${guardrail.reason}`);

      return {
        answer: guardrail.reason ?? "Agent stopped by guardrail.",
        iterations: trace.length,
        trace,
        stoppedBy: "guardrail",
      };
    }

    // Call the model.
    process.stdout.write(`[iter ${iterationIndex}] calling model... `);

    const response = await client.chat.completions.create({
      model,
      max_tokens: 1000,
      messages,
      tools: tools.definitions,
    });

    const choice = response.choices[0];

    if (!choice) {
      throw new Error("The model returned no response choices.");
    }

    const contextSize = messages.length;

    console.log(choice.finish_reason);

    messages.push(choice.message as ChatCompletionMessageParam);

    // Return the model's final answer.
    if (choice.finish_reason === "stop") {
      trace.push({
        index: iterationIndex,
        outcome: "answer",
        toolEvents: [],
        contextSize,
      });

      return {
        answer: choice.message.content ?? "(no response)",
        iterations: trace.length,
        trace,
        stoppedBy: "model",
      };
    }

    // Execute requested tools and feed their results back to the model.
    if (choice.finish_reason === "tool_calls") {
      const toolEvents: ToolEvent[] = [];

      for (const call of choice.message.tool_calls ?? []) {
        const name = call.function.name;
        const args = JSON.parse(call.function.arguments) as Record<string, unknown>;

        const tool = tools.byName.get(name);

        process.stdout.write(
          `           → ${name}(${JSON.stringify(args)}) ... `,
        );

        let result: string;

        try {
          result = tool
            ? await tool.execute(args)
            : `Unknown tool: "${name}"`;

          console.log("done");
        } catch (err) {
          result = `Error: ${err instanceof Error ? err.message : String(err)}`;
          console.log("error");
        }

        toolEvents.push({
          tool: name,
          args,
          result,
        });

        messages.push({
          role: "tool",
          tool_call_id: call.id,
          content: result,
        });
      }

      trace.push({
        index: iterationIndex,
        outcome: "tool_calls",
        toolEvents,
        contextSize,
      });

      continue;
    }

    // Handle unexpected model finish reasons instead of looping forever.
    throw new Error(
      `Unexpected model finish reason: ${choice.finish_reason}`,
    );
  }
}
