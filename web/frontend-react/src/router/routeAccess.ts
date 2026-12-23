export type RouteAccess = "wait" | "redirect" | "allow";

interface SessionState {
  isAuthenticated: boolean;
  isLoading: boolean;
  sessionChecked: boolean;
}

/**
 * Decides what a protected route shows. Until the cookie session has been
 * checked once, an unauthenticated state only means "unknown yet": waiting
 * avoids sending a reloaded page to /login.
 */
export function routeAccess(s: SessionState): RouteAccess {
  if (!s.sessionChecked || s.isLoading) return "wait";
  return s.isAuthenticated ? "allow" : "redirect";
}

/**
 * Where to send a student after login: the protected page that redirected them
 * (passed in router state), restricted to in-site paths so it cannot become an
 * open redirect.
 */
export function returnPath(state: unknown): string {
  const from = (state as { from?: unknown } | null | undefined)?.from;
  if (typeof from !== "string" || !from.startsWith("/") || from.startsWith("//") || from.startsWith("/login")) {
    return "/dashboard";
  }
  return from;
}
