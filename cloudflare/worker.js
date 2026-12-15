const BOT_ID = "7b61391f-508c-40c0-9a6c-43fa52f1c5f3";

const ALLOWED_ORIGINS = [
  "https://tanazemami1390-cpu.github.io",
  "http://localhost:5173",
];

function corsHeaders(origin) {
  const headers = {
    "Access-Control-Allow-Methods": "POST, OPTIONS",
    "Access-Control-Allow-Headers": "Content-Type",
    "Content-Type": "application/json; charset=utf-8",
    "Vary": "Origin",
  };
  if (ALLOWED_ORIGINS.includes(origin)) {
    headers["Access-Control-Allow-Origin"] = origin;
  }
  return headers;
}

function json(data, status, headers) {
  return new Response(JSON.stringify(data), { status, headers });
}

function safeText(value, max = 500) {
  return String(value || "")
    .replace(/Bearer\s+[^\s"']+/gi, "Bearer [REDACTED]")
    .replace(/(api[_-]?key|token|secret)\s*[:=]\s*[^\s,"'}]+/gi, "$1=[REDACTED]")
    .slice(0, max);
}

async function readUpstream(response) {
  const raw = await response.text();
  let data = null;
  try {
    data = raw ? JSON.parse(raw) : {};
  } catch {
    data = null;
  }
  return { raw, data };
}

async function fetchMetisWithRetry(url, options, attempts = 3) {
  let response;
  let lastError;
  for (let attempt = 0; attempt < attempts; attempt++) {
    try {
      response = await fetch(url, options);
      if (![522, 502, 503, 504].includes(response.status) || attempt === attempts - 1) {
        return response;
      }
    } catch (error) {
      lastError = error;
      if (attempt === attempts - 1) throw error;
    }
    // Retry only transient connection/gateway failures, with a short backoff.
    await new Promise((resolve) => setTimeout(resolve, 800 * (attempt + 1)));
  }
  if (lastError) throw lastError;
  return response;
}

function extractReply(data) {
  const candidates = [
    data?.content,
    data?.message?.content,
    data?.data?.content,
    data?.message?.message?.content,
    data?.data?.message?.content,
  ];
  for (const candidate of candidates) {
    if (typeof candidate === "string" && candidate.trim()) return candidate.trim();
    if (Array.isArray(candidate)) {
      const text = candidate
        .filter((part) => part && (part.type === "text" || typeof part.text === "string"))
        .map((part) => part.text || "")
        .join("\n")
        .trim();
      if (text) return text;
    }
  }
  return "";
}

export default {
  async fetch(request, env) {
    const origin = request.headers.get("Origin") || "";
    const headers = corsHeaders(origin);

    // A safe health check: confirms the deployed Worker is running without exposing secrets.
    if (request.method === "GET" && new URL(request.url).pathname === "/health") {
      return json({
        worker: "ok",
        secretConfigured: Boolean(env.METIS_API_KEY),
        botConfigured: Boolean(BOT_ID),
      }, 200, { "Content-Type": "application/json; charset=utf-8", "Cache-Control": "no-store" });
    }

    if (request.method === "OPTIONS") {
      return new Response(null, { status: 204, headers });
    }
    if (!ALLOWED_ORIGINS.includes(origin)) {
      return json({ error: "Origin not allowed" }, 403, headers);
    }
    if (request.method !== "POST") {
      return json({ error: "Method not allowed" }, 405, headers);
    }
    if (!env.METIS_API_KEY) {
      return json({ error: "Worker secret METIS_API_KEY is missing", stage: "configuration" }, 500, headers);
    }

    let stage = "request";
    try {
      let body;
      try {
        body = await request.json();
      } catch {
        return json({ error: "Request body is not valid JSON", stage: "request" }, 400, headers);
      }

      const message = body?.message;
      let sessionId = body?.sessionId || null;

      if (typeof message !== "string" || !message.trim()) {
        return json({ error: "Message is required", stage: "validation" }, 400, headers);
      }
      if (message.length > 4000) {
        return json({ error: "Message is too long", stage: "validation" }, 400, headers);
      }

      const apiHeaders = {
        "X-Api-Key": env.METIS_API_KEY,
        "Content-Type": "application/json",
        Accept: "application/json",
      };

      if (!sessionId) {
        stage = "create_session";
        const sessionResponse = await fetchMetisWithRetry("https://api.metisai.ir/api/v1/chat/session", {
          method: "POST",
          headers: apiHeaders,
          // Match Metis's published create-session example, including optional fields.
          body: JSON.stringify({
            botId: BOT_ID,
            user: { id: crypto.randomUUID(), name: "_" },
            initialMessages: [],
          }),
        });
        const upstream = await readUpstream(sessionResponse);
        if (!sessionResponse.ok || !upstream.data?.id) {
          const detail = safeText(upstream.raw);
          console.error("Metis create-session failed", {
            status: sessionResponse.status,
            contentType: sessionResponse.headers.get("content-type"),
            detail,
          });
          return json({
            error: "Metis session creation failed",
            stage,
            upstreamStatus: sessionResponse.status,
            detail: detail || "No response body",
          }, 502, headers);
        }
        sessionId = upstream.data.id;
      }

      stage = "send_message";
      const messageResponse = await fetch(
        `https://api.metisai.ir/api/v1/chat/session/${encodeURIComponent(sessionId)}/message`,
        {
          method: "POST",
          headers: apiHeaders,
          body: JSON.stringify({
            message: { content: message.trim(), type: "USER" },
          }),
        }
      );
      const upstream = await readUpstream(messageResponse);

      if (!messageResponse.ok) {
        const detail = safeText(upstream.raw);
        console.error("Metis message request failed", {
          status: messageResponse.status,
          contentType: messageResponse.headers.get("content-type"),
          detail,
        });
        return json({
          error: "Metis could not process the message",
          stage,
          upstreamStatus: messageResponse.status,
          detail: detail || "No response body",
        }, 502, headers);
      }

      if (!upstream.data) {
        console.error("Metis returned non-JSON response", {
          status: messageResponse.status,
          contentType: messageResponse.headers.get("content-type"),
          detail: safeText(upstream.raw),
        });
        return json({
          error: "Metis returned an unreadable response",
          stage,
          upstreamStatus: messageResponse.status,
          detail: safeText(upstream.raw),
        }, 502, headers);
      }

      const reply = extractReply(upstream.data);
      if (!reply) {
        console.error("Metis response did not contain recognized reply text", {
          keys: Object.keys(upstream.data || {}),
        });
        return json({
          error: "Metis response did not contain reply text",
          stage,
          responseFields: Object.keys(upstream.data || {}),
        }, 502, headers);
      }

      return json({
        sessionId,
        reply,
        billing: upstream.data.billing || null,
        tokenUsage: upstream.data.tokenUsage || null,
      }, 200, headers);
    } catch (error) {
      console.error("Worker request failed", {
        stage,
        name: error?.name || "Error",
        message: safeText(error?.message || "Unknown error"),
      });
      return json({
        error: "Worker request failed",
        stage,
        detail: safeText(error?.message || "Unknown error"),
      }, 500, headers);
    }
  },
};
