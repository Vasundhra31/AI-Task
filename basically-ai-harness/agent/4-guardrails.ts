
export type GuardrailResult = {
  allowed: boolean;
  reason?: string;
};

const MAX_ITERATIONS = 10;
const MAX_CONTEXT_MESSAGES = 20;

export function checkGuardrails(
  iteration: number,
  contextSize: number,
): GuardrailResult {
  if (iteration > MAX_ITERATIONS) {
    return {
      allowed: false,
      reason: `Maximum iterations (${MAX_ITERATIONS}) reached.`,
    };
  }

  if (contextSize > MAX_CONTEXT_MESSAGES) {
    return {
      allowed: false,
      reason: `Maximum context messages (${MAX_CONTEXT_MESSAGES}) exceeded.`,
    };
  }

  return { allowed: true };
}
