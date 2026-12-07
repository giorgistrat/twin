"""Styling constants for the digital twin Gradio app.

Design direction (frontend-design skill): neutral greys for every surface, one
accent colour (blue) used for the user's messages, the send button, links and
focus states. No brown tints, no purple, no competing accents, and no entrance
animation so streamed replies appear immediately.
"""

GOLD = "#ecad0a"
BLUE = "#209dd7"
PURPLE = "#753991"

EXAMPLES = [
    "Tell me about your background and experience.",
    "What kinds of projects are you working on now?",
    "What are your strongest technical skills?",
    "How can I get in touch with you?",
]

CSS = """
:root {
  --twin-accent: #209dd7;
  --twin-accent-hover: #3aaee3;
  --twin-bg: #101012;
  --twin-surface: #17171a;
  --twin-surface-2: #202024;
  --twin-border: #2a2a2e;
  --twin-border-strong: #3a3a40;
  --twin-text: #ededf0;
  --twin-muted: #8e8e96;
  --twin-font: ui-sans-serif, -apple-system, BlinkMacSystemFont, 'Segoe UI', system-ui, sans-serif;
  --twin-mono: ui-monospace, 'SF Mono', Menlo, Consolas, monospace;
}

/* Light mode: Gradio adds `.dark` to <body> when dark; absence = light. */
body:not(.dark) {
  --twin-bg: #f5f5f7;
  --twin-surface: #ffffff;
  --twin-surface-2: #ededf0;
  --twin-border: #dcdce1;
  --twin-border-strong: #b9b9c0;
  --twin-text: #18181b;
  --twin-muted: #6c6c75;
}

footer, .built-with, .show-api, .api-docs { display: none !important; }

html, body, gradio-app, .gradio-container {
  background: var(--twin-bg) !important;
  color: var(--twin-text) !important;
  font-family: var(--twin-font) !important;
}

/* ---------- Layout: one centred column ---------- */
.gradio-container {
  max-width: 820px !important;
  width: 100% !important;
  margin: 0 auto !important;
  padding: 40px 24px 56px !important;
}
.gradio-container .main,
.gradio-container .contain,
.gradio-container .wrap { max-width: 100% !important; min-width: 0 !important; }

/* ---------- Title ---------- */
.gradio-container h1 {
  color: var(--twin-text) !important;
  font-size: 28px !important;
  font-weight: 650 !important;
  letter-spacing: -0.02em !important;
  line-height: 1.2 !important;
  border-left: 3px solid var(--twin-accent);
  padding-left: 14px !important;
  margin: 0 0 6px !important;
  text-align: left !important;
}
.gradio-container h1 + p,
.gradio-container .prose p:first-of-type {
  color: var(--twin-muted) !important;
  font-size: 15px !important;
  margin: 0 0 20px 17px !important;
}

/* ---------- Chatbot frame ---------- */
.chatbot, .chatbot.block {
  background: var(--twin-surface) !important;
  border: 1px solid var(--twin-border) !important;
  border-radius: 0 !important;
  min-height: 480px !important;
  box-shadow: none !important;
}
.chatbot .block-label, .chatbot > label, .chatbot .label-wrap { display: none !important; }
.chatbot .placeholder, .chatbot .placeholder * { color: var(--twin-muted) !important; }

/* ---------- Messages ----------
   Gradio nests several wrappers (.message, .message-content, span.prose).
   Only the outer bubble gets a fill; the inner wrappers are transparent
   with no borders, which removes the stray vertical lines and tints. */
.message-row .message,
.message-row .message-bubble,
.message-row .bubble,
[data-testid="user"] .message,
[data-testid="bot"] .message {
  border: 0 !important;
  box-shadow: none !important;
  border-radius: 0 !important;
  padding: 10px 14px !important;
  font-size: 15px !important;
  line-height: 1.6 !important;
}

.message-row .message .message,
.message-row .message .bubble,
.message-row .message-content,
.message-row .prose,
.message-row .prose.chatbot,
.message-row span.md,
[data-testid="user"] .message-content,
[data-testid="bot"] .message-content,
[data-testid="user"] .prose,
[data-testid="bot"] .prose {
  background: transparent !important;
  border: 0 !important;
  box-shadow: none !important;
  padding: 0 !important;
  margin: 0 !important;
  color: inherit !important;
}

/* User: solid accent bubble, white text */
.message-row.user-row .message,
.message-row.user-row .message-bubble,
.message-row.user-row .bubble,
.message-row[data-role="user"] .message,
[data-testid="user"] .message {
  background: var(--twin-accent) !important;
  color: #ffffff !important;
}

/* Twin: neutral surface, no stripe */
.message-row.bot-row .message,
.message-row.bot-row .message-bubble,
.message-row.bot-row .bubble,
.message-row[data-role="assistant"] .message,
[data-testid="bot"] .message {
  background: var(--twin-surface-2) !important;
  color: var(--twin-text) !important;
}

.message-row .prose p,
.message-row .message p {
  font-size: 15px !important;
  line-height: 1.6 !important;
  margin: 0 0 10px !important;
  color: inherit !important;
}
.message-row .prose p:last-child,
.message-row .message p:last-child { margin-bottom: 0 !important; }

.message-row .prose a,
.message-row .message a {
  color: var(--twin-accent) !important;
  text-decoration: underline;
  text-underline-offset: 3px;
}
[data-testid="user"] .prose a { color: #ffffff !important; }

.message-row code {
  font-family: var(--twin-mono) !important;
  font-size: 13px !important;
  background: var(--twin-bg) !important;
  padding: 1px 5px !important;
}

/* ---------- Input area: one neutral frame, one send button ---------- */
.input-container,
.input-container label,
.input-container .container,
form:has(textarea),
.multimodal-textbox,
.chatbot-input,
.gradio-container .form {
  background: var(--twin-surface) !important;
  box-shadow: none !important;
}

textarea, input[type="text"] {
  background: var(--twin-surface) !important;
  border: 1px solid var(--twin-border-strong) !important;
  border-radius: 0 !important;
  color: var(--twin-text) !important;
  font-family: var(--twin-font) !important;
  font-size: 15px !important;
  line-height: 1.5 !important;
  padding: 12px 14px !important;
  min-height: 48px !important;
  box-shadow: none !important;
}
.input-container textarea {
  border: 0 !important;
}
textarea:focus, input[type="text"]:focus {
  border-color: var(--twin-accent) !important;
  outline: none !important;
}
textarea::placeholder, input::placeholder { color: var(--twin-muted) !important; }

/* Send button: the one solid accent, matching the user's bubble */
button.submit-button,
button.submit,
button.primary,
button[variant="primary"] {
  background: var(--twin-accent) !important;
  border: 1px solid var(--twin-accent) !important;
  border-radius: 0 !important;
  color: #ffffff !important;
  align-self: stretch !important;
}
button.submit-button:hover,
button.submit:hover,
button.primary:hover,
button[variant="primary"]:hover {
  background: var(--twin-accent-hover) !important;
  border-color: var(--twin-accent-hover) !important;
  color: #ffffff !important;
}
/* Button size matches the input height */
button.submit-button,
button.submit {
  width: 48px !important;
  min-width: 48px !important;
  height: auto !important;
  min-height: 48px !important;
  padding: 0 !important;
}

/* Replace the thin outline glyph with a solid arrow drawn via mask */
button.submit-button svg,
button.submit svg,
button.primary svg,
button[variant="primary"] svg {
  display: none !important;
}
button.submit-button::before,
button.submit::before,
button.primary::before,
button[variant="primary"]::before {
  content: "";
  width: 20px;
  height: 20px;
  background-color: #ffffff;
  -webkit-mask: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath d='M2.5 3.2c-.3-.2-.7 0-.8.3-.1.2-.1.4 0 .6l3.6 7.9-3.6 7.9c-.1.2-.1.4 0 .6.2.3.5.4.8.3l18-8.5c.3-.1.5-.4.5-.7s-.2-.6-.5-.7z'/%3E%3C/svg%3E") center / contain no-repeat;
          mask: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath d='M2.5 3.2c-.3-.2-.7 0-.8.3-.1.2-.1.4 0 .6l3.6 7.9-3.6 7.9c-.1.2-.1.4 0 .6.2.3.5.4.8.3l18-8.5c.3-.1.5-.4.5-.7s-.2-.6-.5-.7z'/%3E%3C/svg%3E") center / contain no-repeat;
}

/* Other buttons: quiet outline */
button {
  font-family: var(--twin-font) !important;
  font-size: 14px !important;
  font-weight: 500 !important;
  letter-spacing: 0 !important;
  text-transform: none !important;
  border-radius: 0 !important;
  color: var(--twin-text) !important;
  background: transparent !important;
  border: 1px solid var(--twin-border-strong) !important;
  transition: border-color 0.15s ease, color 0.15s ease;
}
button:hover { border-color: var(--twin-accent) !important; color: var(--twin-accent) !important; }
button:focus-visible { outline: 2px solid var(--twin-accent) !important; outline-offset: 2px; }

/* ---------- Example prompts: a plain list ---------- */
.examples, .examples-holder, [data-testid="examples"] {
  background: transparent !important;
  border: 0 !important;
  padding: 0 !important;
  margin-top: 16px !important;
}
.examples button, .example, [data-testid="examples"] button {
  background: transparent !important;
  border: 0 !important;
  border-bottom: 1px solid var(--twin-border) !important;
  color: var(--twin-muted) !important;
  font-size: 14px !important;
  font-weight: 400 !important;
  text-align: left !important;
  padding: 10px 2px !important;
  min-height: 0 !important;
  display: block !important;
  width: 100% !important;
}
.examples button:hover, .example:hover, [data-testid="examples"] button:hover {
  color: var(--twin-accent) !important;
  border-bottom-color: var(--twin-accent) !important;
  background: transparent !important;
}

/* ---------- Icon buttons (copy, retry, clear) ---------- */
.icon-button, .chatbot .icon-button {
  color: var(--twin-muted) !important;
  background: transparent !important;
  border: 0 !important;
  padding: 4px !important;
  min-height: 0 !important;
}
.icon-button:hover, .chatbot .icon-button:hover { color: var(--twin-accent) !important; }

/* ---------- Scrollbar and selection ---------- */
::-webkit-scrollbar { width: 10px; height: 10px; }
::-webkit-scrollbar-track { background: var(--twin-bg); }
::-webkit-scrollbar-thumb { background: var(--twin-border-strong); }
::-webkit-scrollbar-thumb:hover { background: var(--twin-muted); }
::selection { background: var(--twin-accent); color: #ffffff; }

/* ---------- Mobile ---------- */
@media (max-width: 640px) {
  .gradio-container { padding: 24px 14px 40px !important; }
  .gradio-container h1 { font-size: 22px !important; }
}
"""

JS = """
() => {
  document.title = 'Digital Twin';

  const focusInput = () => {
    const areas = document.querySelectorAll('textarea');
    if (areas.length) areas[areas.length - 1].focus();
  };
  setTimeout(focusInput, 300);

  // Re-focus the message field whenever Gradio re-enables it
  // (i.e. after the assistant finishes responding).
  const watchTextarea = (area) => {
    if (area.dataset.twinWatched) return;
    area.dataset.twinWatched = '1';
    let wasDisabled = area.disabled || area.readOnly;
    new MutationObserver(() => {
      const isDisabled = area.disabled || area.readOnly;
      if (wasDisabled && !isDisabled) area.focus();
      wasDisabled = isDisabled;
    }).observe(area, { attributes: true, attributeFilter: ['disabled', 'readonly'] });
  };

  const scan = () => document.querySelectorAll('textarea').forEach(watchTextarea);
  setTimeout(scan, 500);
  new MutationObserver(scan).observe(document.body, { childList: true, subtree: true });
}
"""
