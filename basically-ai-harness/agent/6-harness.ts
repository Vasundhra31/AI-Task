
import { createTools } from "./1-tools.js";
import { createContext } from "./3-context.js";
import { runLoop, type LoopResult } from "./5-loop.js";
import { BrowserSession } from "./browser.js";

export type HarnessOptions = {
  model: string;
  task: string;
};

export async function runHarness(
  options: HarnessOptions,
): Promise<LoopResult> {
  const session = new BrowserSession();

  try {
    await session.open();

    const tools = createTools(session);
    const messages = createContext(options.task);

    return await runLoop(
      options.model,
      messages,
      tools,
    );
  } finally {
    await session.close();
  }
}
